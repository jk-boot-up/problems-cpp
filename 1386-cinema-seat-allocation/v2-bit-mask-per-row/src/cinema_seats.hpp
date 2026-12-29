#pragma once

#include <vector>

#include "my_hash_map.hpp"

class CinemaSeats {
public:
    int maxNumberOfFamilies(int n, const std::vector<std::vector<int>>& reservedSeats) {
        MyHashMap<int, int> reserved;  // row -> bit mask of its reserved seats
        for (const std::vector<int>& s : reservedSeats) reserved[s[0]] |= 1 << s[1];
        const int left = 0b0000111100, right = 0b1111000000, middle = 0b0011110000;
        int groups = 2 * (n - static_cast<int>(reserved.size()));
        for (int row : reserved.values()) {
            bool l = (row & left) == 0, r = (row & right) == 0;
            if (l && r) groups += 2;
            else if (l || r || (row & middle) == 0) ++groups;
        }
        return groups;
    }
};
