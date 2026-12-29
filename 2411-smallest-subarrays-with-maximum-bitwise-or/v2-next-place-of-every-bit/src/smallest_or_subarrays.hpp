#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SmallestOrSubarrays {
public:
    std::vector<int> smallestSubarrays(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> next(30);
        std::vector<int> out(n);
        for (int i = n - 1; i >= 0; --i) {
            int end = i;
            for (int b = 0; b < 30; ++b) {
                if (((nums[i] >> b) & 1) == 1) next[b] = i;
                end = std::max(end, next[b]);
            }
            out[i] = end - i + 1;
        }
        return out;
    }
};
