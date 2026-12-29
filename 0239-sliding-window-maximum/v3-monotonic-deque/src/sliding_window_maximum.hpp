#pragma once

#include <deque>
#include <iterator>
#include <vector>

class SlidingWindowMaximum {
public:
    std::vector<int> maxSlidingWindow(const std::vector<int>& nums, int k) {
        std::vector<int> out(std::ssize(nums) - k + 1);
        std::deque<int> dq;
        for (int i = 0; i < std::ssize(nums); ++i) {
            while (!dq.empty() && nums[dq.back()] <= nums[i]) dq.pop_back();
            dq.push_back(i);
            if (dq.front() <= i - k) dq.pop_front();
            if (i >= k - 1) out[i - k + 1] = nums[dq.front()];
        }
        return out;
    }
};
