#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

class LeftRightDifferences {
public:
    std::vector<int> leftRightDifference(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> left(n);
        std::vector<int> right(n);
        std::vector<int> out(n);
        for (int i = 1; i < n; ++i) left[i] = left[i - 1] + nums[i - 1];
        for (int i = n - 2; i >= 0; --i) right[i] = right[i + 1] + nums[i + 1];
        for (int i = 0; i < n; ++i) out[i] = std::abs(left[i] - right[i]);
        return out;
    }
};
