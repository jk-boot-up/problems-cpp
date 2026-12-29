#pragma once

#include <iterator>
#include <vector>

class NiceSubarrays {
public:
    int numberOfSubarrays(const std::vector<int>& nums, int k) {
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int odd = 0;
            for (int j = i; j < std::ssize(nums) && odd <= k; ++j) {
                odd += nums[j] % 2;
                if (odd == k) ++total;
            }
        }
        return total;
    }
};
