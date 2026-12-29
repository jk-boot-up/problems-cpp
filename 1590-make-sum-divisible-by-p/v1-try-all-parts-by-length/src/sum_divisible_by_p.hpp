#pragma once

#include <iterator>
#include <vector>

class SumDivisibleByP {
public:
    int minSubarray(const std::vector<int>& nums, int p) {
        long long total = 0;
        for (int x : nums) total += x;
        if (total % p == 0) return 0;
        for (int length = 1; length < std::ssize(nums); ++length) {
            long long part = 0;
            for (int i = 0; i < std::ssize(nums); ++i) {
                part += nums[i];
                if (i >= length) part -= nums[i - length];
                if (i >= length - 1 && (total - part) % p == 0) return length;
            }
        }
        return -1;
    }
};
