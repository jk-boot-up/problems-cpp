#pragma once

#include <iterator>
#include <vector>

class EqualGcdSubsequences {
public:
    int subsequencePairCount(const std::vector<int>& nums) {
        return static_cast<int>(count(nums, 0, 0, 0) % 1'000'000'007);
    }

private:
    long long count(const std::vector<int>& nums, int i, int a, int b) {
        if (i == std::ssize(nums)) return a == b && a > 0 ? 1 : 0;
        return count(nums, i + 1, a, b) + count(nums, i + 1, gcd(a, nums[i]), b) +
               count(nums, i + 1, a, gcd(b, nums[i]));
    }

    int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }
};
