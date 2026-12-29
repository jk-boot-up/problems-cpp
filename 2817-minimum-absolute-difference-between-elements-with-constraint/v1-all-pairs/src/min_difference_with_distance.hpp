#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <vector>

class MinDifferenceWithDistance {
public:
    int minAbsoluteDifference(const std::vector<int>& nums, int x) {
        int best = INT_MAX;
        std::vector<int> a = nums;
        for (int i = 0; i < std::ssize(a); ++i)
            for (int j = i + x; j < std::ssize(a); ++j) best = std::min(best, std::abs(a[i] - a[j]));
        return best;
    }
};
