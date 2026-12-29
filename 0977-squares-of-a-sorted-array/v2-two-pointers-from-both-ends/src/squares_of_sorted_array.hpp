#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

class SquaresOfSortedArray {
public:
    std::vector<int> sortedSquares(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> out(n);
        for (int l = 0, r = n - 1, k = n - 1; k >= 0; --k) {
            int larger = std::abs(nums[l]) > std::abs(nums[r]) ? nums[l++] : nums[r--];
            out[k] = larger * larger;
        }
        return out;
    }
};
