#pragma once

#include <iterator>
#include <stdexcept>
#include <vector>

class TwoSum {
public:
    std::vector<int> twoSum(const std::vector<int>& nums, int target) {
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = i + 1; j < std::ssize(nums); ++j) {
                if (nums[i] + nums[j] == target) {
                    return {i, j};
                }
            }
        }
        throw std::invalid_argument("No solution");
    }
};
