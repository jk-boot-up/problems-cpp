#pragma once

#include <iterator>
#include <vector>

class SubarraysDivisibleByK {
public:
    int subarraysDivByK(const std::vector<int>& nums, int k) {
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                if (sum % k == 0) ++total;
            }
        }
        return total;
    }
};
