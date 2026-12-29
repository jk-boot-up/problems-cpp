#pragma once

#include <iterator>
#include <optional>
#include <vector>

class LRUCache {
    struct Entry {
        int key;
        int value;
    };

    int capacity;
    std::vector<Entry> entries;  // most recently used last

public:
    explicit LRUCache(int capacity) : capacity(capacity) {}

    int get(int key) {
        std::optional<Entry> entry = take(key);
        if (!entry) return -1;
        entries.push_back(*entry);
        return entry->value;
    }

    void put(int key, int value) {
        take(key);
        entries.push_back({key, value});
        if (std::ssize(entries) > capacity) entries.erase(entries.begin());
    }

private:
    /** Removes and returns the entry of key, if there is one. */
    std::optional<Entry> take(int key) {
        for (auto it = entries.begin(); it != entries.end(); ++it) {
            if (it->key != key) continue;
            Entry entry = *it;
            entries.erase(it);
            return entry;
        }
        return std::nullopt;
    }
};
