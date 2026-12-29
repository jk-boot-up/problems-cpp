#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <set>
#include <vector>

class MinDifferenceWithDistance {
public:
    int minAbsoluteDifference(const std::vector<int>& nums, int x) {
        std::set<int> allowed;
        int best = INT_MAX;
        for (int i = x; i < std::ssize(nums); ++i) {
            allowed.insert(nums[i - x]);
            int v = nums[i];
            auto above = allowed.lower_bound(v);
            if (above != allowed.end()) best = std::min(best, *above - v);
            if (above != allowed.begin()) best = std::min(best, v - *std::prev(above));
        }
        return best;
    }
};
