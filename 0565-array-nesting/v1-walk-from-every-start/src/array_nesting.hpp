#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ArrayNesting {
public:
    int arrayNesting(const std::vector<int>& nums) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int length = 1;
            for (int i = nums[start]; i != start; i = nums[i]) ++length;
            best = std::max(best, length);
        }
        return best;
    }
};
