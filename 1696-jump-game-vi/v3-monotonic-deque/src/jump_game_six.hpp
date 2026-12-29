#pragma once

#include <deque>
#include <iterator>
#include <vector>

class JumpGameSix {
public:
    int maxResult(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<int> score(n);
        std::deque<int> best;
        for (int i = 0; i < n; ++i) {
            if (!best.empty() && best.front() < i - k) best.pop_front();
            score[i] = nums[i] + (best.empty() ? 0 : score[best.front()]);
            while (!best.empty() && score[best.back()] <= score[i]) best.pop_back();
            best.push_back(i);
        }
        return score[n - 1];
    }
};
