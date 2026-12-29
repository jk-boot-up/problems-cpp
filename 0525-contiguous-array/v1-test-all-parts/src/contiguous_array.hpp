#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ContiguousArray {
public:
    int findMaxLength(const std::vector<int>& nums) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int balance = 0;
            for (int end = start; end < std::ssize(nums); ++end) {
                balance += nums[end] == 1 ? 1 : -1;
                if (balance == 0) best = std::max(best, end - start + 1);
            }
        }
        return best;
    }
};
