#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MemoryAllocator {
    std::vector<int> owner;

public:
    explicit MemoryAllocator(int n) { owner = std::vector<int>(n); }

    int allocate(int size, int mID) {
        for (int i = 0, run = 0; i < std::ssize(owner); ++i) {
            run = owner[i] == 0 ? run + 1 : 0;
            if (run == size) {
                std::fill(owner.begin() + (i - size + 1), owner.begin() + i + 1, mID);
                return i - size + 1;
            }
        }
        return -1;
    }

    int freeMemory(int mID) {
        int freed = 0;
        for (int i = 0; i < std::ssize(owner); ++i) {
            if (owner[i] == mID) {
                owner[i] = 0;
                ++freed;
            }
        }
        return freed;
    }
};
