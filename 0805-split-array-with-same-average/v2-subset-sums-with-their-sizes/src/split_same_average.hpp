#pragma once

#include <iterator>
#include <vector>

class SplitSameAverage {
public:
    bool splitArraySameAverage(const std::vector<int>& nums) {
        int n = std::ssize(nums), total = 0;
        for (int x : nums) total += x;
        std::vector<int> sizes(total + 1);
        sizes[0] = 1;
        for (int x : nums)
            for (int s = total; s >= x; --s) sizes[s] |= sizes[s - x] << 1;
        for (int k = 1; k < n; ++k)
            if (total * k % n == 0 && ((sizes[total * k / n] >> k) & 1) == 1) return true;
        return false;
    }
};
