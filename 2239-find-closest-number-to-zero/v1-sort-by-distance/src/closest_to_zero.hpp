#pragma once

#include <algorithm>
#include <cstdlib>
#include <vector>

class ClosestToZero {
public:
    int findClosestNumber(const std::vector<int>& nums) {
        std::vector<int> list = nums;
        std::stable_sort(list.begin(), list.end(),
                         [](int a, int b) { return std::abs(a) != std::abs(b) ? std::abs(a) < std::abs(b) : a > b; });
        return list.front();
    }
};
