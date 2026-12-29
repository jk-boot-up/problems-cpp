#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <vector>

class MaximumWidthRamp {
public:
    int maxWidthRamp(const std::vector<int>& nums) {
        std::stack<int> starts;
        for (int i = 0; i < std::ssize(nums); ++i)
            if (starts.empty() || nums[i] < nums[starts.top()]) starts.push(i);
        int best = 0;
        for (int j = std::ssize(nums) - 1; j > best; --j)
            while (!starts.empty() && nums[starts.top()] <= nums[j]) {
                best = std::max(best, j - starts.top());
                starts.pop();
            }
        return best;
    }
};
