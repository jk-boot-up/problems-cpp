#pragma once

#include <iterator>
#include <utility>
#include <vector>

#include "my_hash_map.hpp"

class LFUCache {
    struct Entry {
        int value;
        int count;
        int lastUse;
    };

    int capacity;
    MyHashMap<int, Entry> map;
    int clock = 0;

public:
    explicit LFUCache(int capacity) : capacity(capacity) {}

    int get(int key) {
        Entry* e = map.find(key);
        if (e == nullptr) return -1;
        ++e->count;
        e->lastUse = ++clock;
        return e->value;
    }

    void put(int key, int value) {
        if (Entry* e = map.find(key)) {
            e->value = value;
            ++e->count;
            e->lastUse = ++clock;
            return;
        }
        if (std::ssize(map) == capacity) {
            int victim = -1;
            const Entry* worst = nullptr;
            for (const auto& [k, e] : entries()) {
                if (worst == nullptr || e->count < worst->count ||
                    (e->count == worst->count && e->lastUse < worst->lastUse)) {
                    worst = e;
                    victim = k;
                }
            }
            map.erase(victim);
        }
        map.put(key, {value, 1, ++clock});
    }

private:
    std::vector<std::pair<int, const Entry*>> entries() const {
        std::vector<std::pair<int, const Entry*>> out;
        for (const auto& e : map) out.emplace_back(e.key, &e.value);
        return out;
    }
};
