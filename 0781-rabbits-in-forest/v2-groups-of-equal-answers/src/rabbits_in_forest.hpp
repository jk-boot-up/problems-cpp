#pragma once

#include <vector>

#include "my_hash_map.hpp"

class RabbitsInForest {
public:
    int numRabbits(const std::vector<int>& answers) {
        MyHashMap<int, int> places;
        int rabbits = 0;
        for (int x : answers) {
            int free = places.getOrDefault(x, 0);
            if (free == 0) {
                rabbits += x + 1;
                places[x] = x;
            } else places[x] = free - 1;
        }
        return rabbits;
    }
};
