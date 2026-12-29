#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumGap {
public:
    int maximumGap(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int gap = 0;
        for (int i = 1; i < std::ssize(a); ++i) gap = std::max(gap, a[i] - a[i - 1]);
        return gap;
    }
};
