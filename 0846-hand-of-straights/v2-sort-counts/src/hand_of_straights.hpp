#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class HandOfStraights {
public:
    bool isNStraightHand(const std::vector<int>& hand, int groupSize) {
        if (std::ssize(hand) % groupSize != 0) return false;
        MyHashMap<int, int> count;
        for (int c : hand) ++count[c];
        std::vector<int> values = hand;
        std::sort(values.begin(), values.end());
        for (int v : values) {
            int c = count.at(v);
            if (c == 0) continue;
            for (int x = v; x < v + groupSize; ++x) {
                int have = count.getOrDefault(x, 0);
                if (have < c) return false;
                count[x] = have - c;
            }
        }
        return true;
    }
};
