#pragma once

#include "my_hash_set.hpp"

class SmallestInfiniteSet {
    MyHashSet<int> removed;

public:
    int popSmallest() {
        int x = 1;
        while (!removed.insert(x)) ++x;
        return x;
    }

    void addBack(int num) { removed.erase(num); }
};
