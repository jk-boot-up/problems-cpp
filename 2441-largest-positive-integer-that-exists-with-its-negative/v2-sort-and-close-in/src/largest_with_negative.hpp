#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LargestWithNegative {
public:
    int findMaxK(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int left = 0, right = std::ssize(sorted) - 1;
        while (left < right) {
            int sum = sorted[left] + sorted[right];
            if (sum == 0) return sorted[right];
            if (sum < 0) ++left;
            else --right;
        }
        return -1;
    }
};
