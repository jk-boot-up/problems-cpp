#pragma once

#include <iterator>
#include <vector>

class ThreeOdds {
public:
    bool threeConsecutiveOdds(const std::vector<int>& arr) {
        for (int i = 2; i < std::ssize(arr); ++i)
            if ((arr[i - 2] & arr[i - 1] & arr[i] & 1) == 1) return true;
        return false;
    }
};
