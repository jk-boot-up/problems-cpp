#pragma once

#include <cstddef>

#include "my_hash_map.hpp"

/**
 * A hash set written from scratch (no std::unordered_set): it is a MyHashMap whose keys are the elements and whose
 * values are ignored, so it inherits the bucket array, chaining and resizing.
 */
template <typename T>
class MyHashSet {
public:
    MyHashSet() = default;

    template <typename InputIt>
    MyHashSet(InputIt first, InputIt last) {
        for (; first != last; ++first) insert(*first);
    }

    /** Adds value; returns true if it was not already present. */
    bool insert(const T& value) { return map_.putIfAbsent(value, true); }

    bool contains(const T& value) const { return map_.contains(value); }

    /** Removes value; returns true if it was present. */
    bool erase(const T& value) { return map_.erase(value); }

    std::size_t size() const { return map_.size(); }
    bool empty() const { return map_.empty(); }
    void clear() { map_.clear(); }

    /** Walks over the elements in bucket order. */
    class Iterator {
    public:
        using iterator_category = std::forward_iterator_tag;
        using value_type = T;
        using difference_type = std::ptrdiff_t;
        using pointer = const T*;
        using reference = const T&;

        explicit Iterator(typename MyHashMap<T, bool>::template Iterator<const typename MyHashMap<T, bool>::Entry> it)
            : it_(it) {}

        const T& operator*() const { return it_->key; }

        Iterator& operator++() {
            ++it_;
            return *this;
        }

        bool operator==(const Iterator& other) const { return it_ == other.it_; }

    private:
        typename MyHashMap<T, bool>::template Iterator<const typename MyHashMap<T, bool>::Entry> it_;
    };

    Iterator begin() const { return Iterator(map_.begin()); }
    Iterator end() const { return Iterator(map_.end()); }

private:
    MyHashMap<T, bool> map_;
};
