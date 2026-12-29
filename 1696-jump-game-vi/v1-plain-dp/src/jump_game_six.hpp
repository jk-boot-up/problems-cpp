#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class JumpGameSix {
public:
    int maxResult(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<int> score(n);
        score[0] = nums[0];
        for (int i = 1; i < n; ++i) {
            int best = INT_MIN;
            for (int j = std::max(0, i - k); j < i; ++j) best = std::max(best, score[j]);
            score[i] = nums[i] + best;
        }
        return score[n - 1];
    }
};
