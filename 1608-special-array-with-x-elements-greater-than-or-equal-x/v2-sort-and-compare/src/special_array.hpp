#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SpecialArray {
public:
    int specialArray(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        for (int i = 0; i < std::ssize(sorted); ++i) {
            int x = std::ssize(sorted) - i;
            if (sorted[i] >= x && (i == 0 || sorted[i - 1] < x)) return x;
        }
        return -1;
    }
};
