#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BoatsToSavePeople {
public:
    int numRescueBoats(const std::vector<int>& people, int limit) {
        std::vector<int> p = people;
        std::sort(p.begin(), p.end());
        int boats = 0;
        for (int l = 0, r = std::ssize(p) - 1; l <= r; --r) {
            if (p[l] + p[r] <= limit) ++l;
            ++boats;
        }
        return boats;
    }
};
