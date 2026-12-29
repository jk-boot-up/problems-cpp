#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LargestDivisibleSubset {
public:
    std::vector<int> largestDivisibleSubset(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int n = std::ssize(nums), last = 0;
        std::vector<int> size(n), before(n, -1);
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < i; ++j) {
                if (nums[i] % nums[j] != 0 || size[j] + 1 <= size[i]) continue;
                size[i] = size[j] + 1;
                before[i] = j;
            }
            if (size[i] > size[last]) last = i;
        }
        std::vector<int> out;
        for (int i = last; i >= 0; i = before[i]) out.push_back(nums[i]);
        std::reverse(out.begin(), out.end());
        return out;
    }
};
