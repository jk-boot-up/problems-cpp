#pragma once

#include <bit>
#include <cstddef>
#include <iterator>
#include <numeric>
#include <vector>

#include "my_hash_set.hpp"

class SplitSameAverage {
public:
    bool splitArraySameAverage(const std::vector<int>& nums) {
        int n = std::ssize(nums), total = std::accumulate(nums.begin(), nums.end(), 0), half = n / 2;
        if (n == 1) return false;
        std::vector<int> a(n);
        for (int i = 0; i < n; ++i) a[i] = n * nums[i] - total;
        std::vector<int> left = sums({a.begin(), a.begin() + half}), right = sums({a.begin() + half, a.end()});
        MyHashSet<int> some;  // sums of the left half without the full one
        for (int m = 1; m < std::ssize(left) - 1; ++m) some.insert(left[m]);
        int all = left.back();
        if (some.contains(0) || all == 0) return true;
        for (int m = 1; m < std::ssize(right); ++m) {
            if (right[m] == 0 || some.contains(-right[m])) return true;
            if (right[m] == -all && m < std::ssize(right) - 1) return true;
        }
        return false;
    }

private:
    std::vector<int> sums(const std::vector<int>& a) {
        std::vector<int> sum(std::size_t{1} << a.size());
        for (unsigned m = 1; m < sum.size(); ++m) sum[m] = sum[m & (m - 1)] + a[std::countr_zero(m)];
        return sum;
    }
};
