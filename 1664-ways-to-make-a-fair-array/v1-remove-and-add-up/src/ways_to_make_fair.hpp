#pragma once

#include <iterator>
#include <vector>

class WaysToMakeFair {
public:
    int waysToMakeFair(const std::vector<int>& nums) {
        int ways = 0;
        for (int skip = 0; skip < std::ssize(nums); ++skip) {
            int difference = 0;
            for (int i = 0; i < std::ssize(nums); ++i) {
                if (i == skip) continue;
                int at = i < skip ? i : i - 1;
                difference += at % 2 == 0 ? nums[i] : -nums[i];
            }
            if (difference == 0) ++ways;
        }
        return ways;
    }
};
