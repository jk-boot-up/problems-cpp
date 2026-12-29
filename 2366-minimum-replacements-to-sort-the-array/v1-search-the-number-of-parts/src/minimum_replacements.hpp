#pragma once

#include <iterator>
#include <vector>

class MinimumReplacements {
public:
    long long minimumReplacement(const std::vector<int>& nums) {
        long long operations = 0;
        int limit = nums.back();
        for (int i = std::ssize(nums) - 2; i >= 0; --i) {
            int parts = 1;
            while (nums[i] > static_cast<long long>(parts) * limit) ++parts;
            operations += parts - 1;
            limit = nums[i] / parts;
        }
        return operations;
    }
};
