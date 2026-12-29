#pragma once

#include <iterator>
#include <stdexcept>
#include <vector>

class TwoSumII {
public:
    std::vector<int> twoSum(const std::vector<int>& numbers, int target) {
        int l = 0, r = std::ssize(numbers) - 1;
        while (l < r) {
            int sum = numbers[l] + numbers[r];
            if (sum == target) {
                return {l + 1, r + 1};
            } else if (sum < target) {
                ++l;
            } else {
                --r;
            }
        }
        throw std::invalid_argument("No solution");
    }
};
