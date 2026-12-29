#pragma once

#include <algorithm>
#include <deque>
#include <iterator>
#include <vector>

class LongestSubarrayWithinLimit {
public:
    int longestSubarray(const std::vector<int>& nums, int limit) {
        std::deque<int> maxQ;
        std::deque<int> minQ;
        int lo = 0, best = 0;
        for (int hi = 0; hi < std::ssize(nums); ++hi) {
            int v = nums[hi];
            while (!maxQ.empty() && maxQ.back() < v) maxQ.pop_back();
            while (!minQ.empty() && minQ.back() > v) minQ.pop_back();
            maxQ.push_back(v);
            minQ.push_back(v);
            while (maxQ.front() - minQ.front() > limit) {
                if (maxQ.front() == nums[lo]) maxQ.pop_front();
                if (minQ.front() == nums[lo]) minQ.pop_front();
                ++lo;
            }
            best = std::max(best, hi - lo + 1);
        }
        return best;
    }
};
