#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestConsecutiveSequence {
public:
    int longestConsecutive(const std::vector<int>& nums) {
        if (std::ssize(nums) == 0) return 0;
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int best = 1, run = 1;
        for (int i = 1; i < std::ssize(a); ++i) {
            if (a[i] == a[i - 1]) continue;
            run = (a[i] == a[i - 1] + 1) ? run + 1 : 1;
            best = std::max(best, run);
        }
        return best;
    }
};
