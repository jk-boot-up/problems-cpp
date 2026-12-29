#pragma once

#include <cstddef>
#include <cstdint>
#include <functional>
#include <iterator>
#include <memory>
#include <optional>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

// ---------------------------------------------------------------------------------------------------------------------
// Hash codes. An integer is its own hash code; text and lists use the polynomial h = 31 * h + next.
// Unsigned arithmetic is used because it wraps around on overflow; signed overflow is undefined in C++.
// ---------------------------------------------------------------------------------------------------------------------
inline std::uint32_t hashOf(int x) { return static_cast<std::uint32_t>(x); }
inline std::uint32_t hashOf(char c) { return static_cast<unsigned char>(c); }
inline std::uint32_t hashOf(bool b) { return b ? 1231u : 1237u; }

inline std::uint32_t hashOf(long long x) {
    const auto u = static_cast<std::uint64_t>(x);
    return static_cast<std::uint32_t>(u ^ (u >> 32));
}

inline std::uint32_t hashOf(double x) { return hashOf(static_cast<long long>(std::hash<double>{}(x))); }

inline std::uint32_t hashOf(const std::string& s) {
    std::uint32_t h = 0;
    for (char c : s) h = 31 * h + hashOf(c);
    return h;
}

template <typename T>
std::uint32_t hashOf(T* pointer) {
    return hashOf(static_cast<long long>(reinterpret_cast<std::intptr_t>(pointer)));
}

template <typename T>
std::uint32_t hashOf(const std::vector<T>& values) {
    std::uint32_t h = 1;
    for (const T& v : values) h = 31 * h + hashOf(v);
    return h;
}

/**
 * A hash map written from scratch (no std::unordered_map), showing the core idea:
 *
 *  1. Buckets: an array of slots. A key's hash code picks the slot: index = spread(hash) & (capacity - 1).
 *     The capacity is a power of two, so the AND keeps the low bits and acts as a cheap modulo.
 *  2. Spreading: h ^ (h >> 16) mixes the high bits into the low bits, so keys whose hash codes differ only in high
 *     bits still land in different buckets.
 *  3. Collisions: keys that land in the same bucket are chained in a singly linked list.
 *  4. Resizing: when size exceeds capacity * 0.75 the array doubles and every entry is re-bucketed, which keeps the
 *     chains short, so lookups, insertions and removals stay O(1) on average.
 *
 * A key type needs operator== and an overload of hashOf().
 */
template <typename K, typename V>
class MyHashMap {
public:
    /** One key/value pair in a bucket's chain. */
    struct Entry {
        const K key;
        V value;

    private:
        friend class MyHashMap;
        std::uint32_t hash;
        std::unique_ptr<Entry> next;

        Entry(K k, V v, std::uint32_t h, std::unique_ptr<Entry> n)
            : key(std::move(k)), value(std::move(v)), hash(h), next(std::move(n)) {}
    };

    /** Walks over all entries, bucket by bucket. */
    template <typename E>
    class Iterator {
    public:
        using iterator_category = std::forward_iterator_tag;
        using value_type = E;
        using difference_type = std::ptrdiff_t;
        using pointer = E*;
        using reference = E&;

        Iterator(const std::vector<std::unique_ptr<Entry>>* buckets, std::size_t bucket)
            : buckets_(buckets), bucket_(bucket) {
            if (bucket_ < buckets_->size()) entry_ = (*buckets_)[bucket_].get();
            skipEmpty();
        }

        E& operator*() const { return *entry_; }
        E* operator->() const { return entry_; }

        Iterator& operator++() {
            entry_ = entry_->next.get();
            skipEmpty();
            return *this;
        }

        bool operator==(const Iterator& other) const { return entry_ == other.entry_; }

    private:
        void skipEmpty() {
            while (entry_ == nullptr && ++bucket_ < buckets_->size()) entry_ = (*buckets_)[bucket_].get();
        }

        const std::vector<std::unique_ptr<Entry>>* buckets_;
        std::size_t bucket_;
        Entry* entry_ = nullptr;
    };

    MyHashMap() : buckets_(kInitialCapacity) {}

    MyHashMap(const MyHashMap& other) : buckets_(kInitialCapacity) {
        for (const Entry& e : other) put(e.key, e.value);
    }

    MyHashMap(MyHashMap&& other) noexcept
        : buckets_(std::exchange(other.buckets_, std::vector<std::unique_ptr<Entry>>(kInitialCapacity))),
          size_(std::exchange(other.size_, 0)) {}

    MyHashMap& operator=(MyHashMap other) noexcept {
        std::swap(buckets_, other.buckets_);
        std::swap(size_, other.size_);
        return *this;
    }

    /** The value stored under key, or nullptr. The pointer stays valid until that key is erased. */
    V* find(const K& key) { return findValue(key); }
    const V* find(const K& key) const { return findValue(key); }

    /** A copy of the value stored under key, or std::nullopt. */
    std::optional<V> get(const K& key) const {
        const V* value = findValue(key);
        return value == nullptr ? std::nullopt : std::optional<V>(*value);
    }

    V getOrDefault(const K& key, V defaultValue) const {
        const V* value = findValue(key);
        return value == nullptr ? defaultValue : *value;
    }

    V& at(const K& key) { return *require(findValue(key)); }
    const V& at(const K& key) const { return *require(findValue(key)); }

    bool contains(const K& key) const { return findValue(key) != nullptr; }

    /** The value stored under key, inserting a default value (0, empty, nullptr) first if the key is absent. */
    V& operator[](const K& key) {
        if (V* value = findValue(key)) return *value;
        return insert(key, V{});
    }

    /** Stores value under key; returns true if the key is new. */
    bool put(const K& key, V value) {
        if (V* old = findValue(key)) {
            *old = std::move(value);
            return false;
        }
        insert(key, std::move(value));
        return true;
    }

    /** Stores value only if key is absent; returns true if it was stored. */
    bool putIfAbsent(const K& key, V value) {
        if (contains(key)) return false;
        insert(key, std::move(value));
        return true;
    }

    /** Removes key; returns true if it was present. */
    bool erase(const K& key) {
        const std::uint32_t hash = spread(key);
        std::unique_ptr<Entry>* link = &buckets_[indexFor(hash)];
        while (*link != nullptr) {
            if ((*link)->hash == hash && (*link)->key == key) {
                std::unique_ptr<Entry> removed = std::move(*link);
                *link = std::move(removed->next);
                --size_;
                return true;
            }
            link = &(*link)->next;
        }
        return false;
    }

    std::size_t size() const { return size_; }
    bool empty() const { return size_ == 0; }

    void clear() {
        buckets_ = std::vector<std::unique_ptr<Entry>>(kInitialCapacity);
        size_ = 0;
    }

    Iterator<Entry> begin() { return {&buckets_, 0}; }
    Iterator<Entry> end() { return {&buckets_, buckets_.size()}; }
    Iterator<const Entry> begin() const { return {&buckets_, 0}; }
    Iterator<const Entry> end() const { return {&buckets_, buckets_.size()}; }

    std::vector<K> keys() const {
        std::vector<K> out;
        out.reserve(size_);
        for (const Entry& e : *this) out.push_back(e.key);
        return out;
    }

    std::vector<V> values() const {
        std::vector<V> out;
        out.reserve(size_);
        for (const Entry& e : *this) out.push_back(e.value);
        return out;
    }

private:
    static constexpr std::size_t kInitialCapacity = 16;
    static constexpr double kLoadFactor = 0.75;

    /** Mixes the high bits of the hash code into the low bits. */
    static std::uint32_t spread(const K& key) {
        const std::uint32_t h = hashOf(key);
        return h ^ (h >> 16);
    }

    std::size_t indexFor(std::uint32_t hash) const { return hash & (buckets_.size() - 1); }

    V* findValue(const K& key) const {
        const std::uint32_t hash = spread(key);
        for (Entry* e = buckets_[indexFor(hash)].get(); e != nullptr; e = e->next.get()) {
            if (e->hash == hash && e->key == key) return &e->value;
        }
        return nullptr;
    }

    static V* require(V* value) {
        if (value == nullptr) throw std::out_of_range("MyHashMap: no such key");
        return value;
    }

    V& insert(const K& key, V value) {
        if (static_cast<double>(size_ + 1) > static_cast<double>(buckets_.size()) * kLoadFactor) resize();
        const std::uint32_t hash = spread(key);
        std::unique_ptr<Entry>& head = buckets_[indexFor(hash)];
        head = std::unique_ptr<Entry>(new Entry(key, std::move(value), hash, std::move(head)));  // prepend to the chain
        ++size_;
        return head->value;
    }

    /** Doubles the bucket array and moves every entry to its bucket in the new array. */
    void resize() {
        std::vector<std::unique_ptr<Entry>> old(buckets_.size() * 2);
        std::swap(old, buckets_);
        for (std::unique_ptr<Entry>& head : old) {
            while (head != nullptr) {
                std::unique_ptr<Entry> entry = std::move(head);
                head = std::move(entry->next);
                std::unique_ptr<Entry>& target = buckets_[indexFor(entry->hash)];
                entry->next = std::move(target);
                target = std::move(entry);
            }
        }
    }

    std::vector<std::unique_ptr<Entry>> buckets_;
    std::size_t size_ = 0;
};
