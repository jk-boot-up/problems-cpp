#pragma once

#include <vector>

class ThreeOdds {
public:
    bool threeConsecutiveOdds(const std::vector<int>& arr) {
        int run = 0;
        for (int x : arr) {
            run = x % 2 == 1 ? run + 1 : 0;
            if (run == 3) return true;
        }
        return false;
    }
};
