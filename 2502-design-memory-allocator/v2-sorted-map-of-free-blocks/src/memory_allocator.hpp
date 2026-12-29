#pragma once

#include <iterator>
#include <map>
#include <utility>
#include <vector>

#include "my_hash_map.hpp"

class MemoryAllocator {
    std::map<int, int> free;                                 // start -> length
    MyHashMap<int, std::vector<std::pair<int, int>>> owned;  // mID -> its blocks: start, length

public:
    explicit MemoryAllocator(int n) { free[0] = n; }

    int allocate(int size, int mID) {
        for (auto block = free.begin(); block != free.end(); ++block) {
            auto [start, length] = *block;
            if (length < size) continue;
            free.erase(block);
            if (length > size) free[start + size] = length - size;
            owned[mID].emplace_back(start, size);
            return start;
        }
        return -1;
    }

    int freeMemory(int mID) {
        std::vector<std::pair<int, int>> blocks = owned.getOrDefault(mID, {});
        owned.erase(mID);
        int freed = 0;
        for (auto [start, length] : blocks) {
            freed += length;
            auto right = free.lower_bound(start);
            if (right != free.end() && right->first == start + length) {  // join the free block behind
                length += right->second;
                right = free.erase(right);
            }
            if (right != free.begin()) {
                auto left = std::prev(right);
                if (left->first + left->second == start) {  // join the free block in front
                    left->second += length;
                    continue;
                }
            }
            free[start] = length;
        }
        return freed;
    }
};
