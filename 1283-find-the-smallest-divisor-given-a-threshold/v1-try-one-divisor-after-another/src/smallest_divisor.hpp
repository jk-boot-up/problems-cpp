#pragma once

#include <vector>

class SmallestDivisor {
public:
    int smallestDivisor(const std::vector<int>& nums, int threshold) {
        int divisor = 1;
        while (sum(nums, divisor) > threshold) ++divisor;
        return divisor;
    }

private:
    long long sum(const std::vector<int>& nums, int divisor) {
        long long sum = 0;
        for (int x : nums) sum += (x + divisor - 1) / divisor;
        return sum;
    }
};
