#pragma once

#include <iterator>
#include <numeric>
#include <stdexcept>
#include <vector>

class TwoSumII {
public:
    std::vector<int> twoSum(const std::vector<int>& numbers, int target) {
        for (int i = 0; i < std::ssize(numbers); ++i) {
            int want = target - numbers[i], lo = i + 1, hi = std::ssize(numbers) - 1;
            while (lo <= hi) {
                int mid = std::midpoint(lo, hi);
                if (numbers[mid] == want) return {i + 1, mid + 1};
                if (numbers[mid] < want) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        throw std::invalid_argument("No solution");
    }
};
