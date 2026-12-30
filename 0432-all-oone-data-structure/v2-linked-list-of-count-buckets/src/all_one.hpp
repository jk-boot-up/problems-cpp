#pragma once

#include <iterator>
#include <list>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class AllOne {
    /** A set that can hand out any one element in O(1): a list plus the position of each element. */
    struct KeySet {
        std::vector<std::string> items;
        MyHashMap<std::string, int> at;

        void add(const std::string& s) {
            at[s] = std::ssize(items);
            items.push_back(s);
        }

        void remove(const std::string& s) {
            int i = at.at(s);
            const std::string last = items.back();
            items[i] = last;
            at[last] = i;
            items.pop_back();
            at.erase(s);
        }
    };

    struct Bucket {
        int count;
        KeySet keys;

        explicit Bucket(int count) : count(count) {}
    };

    using Position = std::list<Bucket>::iterator;

    std::list<Bucket> buckets;  // a doubly linked list, lowest count first; its iterators stay valid while others change
    MyHashMap<std::string, Position> where;

public:
    AllOne() = default;

    // The map points into the list, so a copy would point into the original.
    AllOne(const AllOne&) = delete;
    AllOne& operator=(const AllOne&) = delete;

    void inc(const std::string& key) {
        const Position* found = where.find(key);
        if (found == nullptr) {
            if (buckets.empty() || buckets.front().count != 1) buckets.emplace_front(1);
            place(key, buckets.begin());
            return;
        }
        const Position from = *found;
        Position to = std::next(from);
        if (to == buckets.end() || to->count != from->count + 1) to = buckets.emplace(to, from->count + 1);
        place(key, to);
        leave(key, from);
    }

    void dec(const std::string& key) {
        const Position from = where.at(key);
        if (from->count == 1) {
            where.erase(key);
        } else {
            Position to = from;
            if (from == buckets.begin() || (--to)->count != from->count - 1) to = buckets.emplace(from, from->count - 1);
            place(key, to);
        }
        leave(key, from);
    }

    std::string getMaxKey() { return buckets.empty() ? "" : buckets.back().keys.items.front(); }

    std::string getMinKey() { return buckets.empty() ? "" : buckets.front().keys.items.front(); }

private:
    void place(const std::string& key, Position bucket) {
        bucket->keys.add(key);
        where[key] = bucket;
    }

    /** Takes the key out of a bucket, and drops the bucket when it becomes empty. */
    void leave(const std::string& key, Position bucket) {
        bucket->keys.remove(key);
        if (bucket->keys.items.empty()) buckets.erase(bucket);
    }
};
