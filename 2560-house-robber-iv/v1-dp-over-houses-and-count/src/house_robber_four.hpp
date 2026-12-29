#pragma once

#include <algorithm>
#include <climits>
#include <utility>
#include <vector>

class HouseRobberFour {
public:
    int minCapability(const std::vector<int>& nums, int k) {
        int none = INT_MAX;
        std::vector<int> before(k + 1);
        std::vector<int> last(k + 1);
        std::fill(before.begin() + 1, before.begin() + k + 1, none);
        std::fill(last.begin() + 1, last.begin() + k + 1, none);
        for (int x : nums) {
            std::vector<int> now(k + 1);
            for (int j = 1; j <= k; ++j) now[j] = std::min(last[j], std::max(x, before[j - 1]));
            before = last;
            last = std::move(now);
        }
        return last[k];
    }
};
