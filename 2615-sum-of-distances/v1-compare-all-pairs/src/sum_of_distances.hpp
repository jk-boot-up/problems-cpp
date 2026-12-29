#pragma once

#include <iterator>
#include <vector>

class SumOfDistances {
public:
    std::vector<long long> distance(const std::vector<int>& nums) {
        std::vector<long long> out(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = i + 1; j < std::ssize(nums); ++j) {
                if (nums[i] != nums[j]) continue;
                out[i] += j - i;
                out[j] += j - i;
            }
        }
        return out;
    }
};
