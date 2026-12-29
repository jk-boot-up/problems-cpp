#pragma once

#include <algorithm>
#include <iterator>
#include <map>
#include <vector>

class LongestSubarrayWithinLimit {
public:
    int longestSubarray(const std::vector<int>& nums, int limit) {
        std::map<int, int> window;
        int left = 0, best = 0;
        for (int right = 0; right < std::ssize(nums); ++right) {
            ++window[nums[right]];
            while (window.rbegin()->first - window.begin()->first > limit) {
                auto entry = window.find(nums[left++]);
                if (--entry->second == 0) window.erase(entry);
            }
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
