#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <utility>
#include <vector>

class MinimizeMaxPairDifference {
public:
    int minimizeMax(std::vector<int> nums, int p) {
        std::sort(nums.begin(), nums.end());
        int none = INT_MAX;
        std::vector<int> before(p + 1);
        std::vector<int> last(p + 1);
        std::fill(before.begin() + 1, before.begin() + p + 1, none);
        std::fill(last.begin() + 1, last.begin() + p + 1, none);
        for (int i = 1; i < std::ssize(nums); ++i) {
            std::vector<int> now(p + 1);
            for (int j = 1; j <= p; ++j) now[j] = std::min(last[j], std::max(nums[i] - nums[i - 1], before[j - 1]));
            before = last;
            last = std::move(now);
        }
        return last[p];
    }
};
