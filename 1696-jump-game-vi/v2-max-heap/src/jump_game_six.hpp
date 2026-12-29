#pragma once

#include <iterator>
#include <queue>
#include <vector>

class JumpGameSix {
public:
    int maxResult(const std::vector<int>& nums, int k) {
        auto bestOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return b[0] > a[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(bestOrder)> best(bestOrder);
        int score = nums[0];
        best.push({score, 0});
        for (int i = 1; i < std::ssize(nums); ++i) {
            while (best.top()[1] < i - k) best.pop();
            score = best.top()[0] + nums[i];
            best.push({score, i});
        }
        return score;
    }
};
