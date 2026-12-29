#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class WiggleSubsequence {
public:
    int wiggleMaxLength(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = 1;
        std::vector<int> up(n);
        std::vector<int> down(n);
        for (int i = 0; i < n; ++i) {
            up[i] = down[i] = 1;
            for (int j = 0; j < i; ++j) {
                if (nums[j] < nums[i]) up[i] = std::max(up[i], down[j] + 1);
                if (nums[j] > nums[i]) down[i] = std::max(down[i], up[j] + 1);
            }
            best = std::max(best, std::max(up[i], down[i]));
        }
        return best;
    }
};
