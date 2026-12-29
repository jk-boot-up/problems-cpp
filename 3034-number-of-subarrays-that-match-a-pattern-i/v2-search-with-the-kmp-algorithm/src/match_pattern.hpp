#pragma once

#include <iterator>
#include <vector>

class MatchPattern {
public:
    int countMatchingSubarrays(const std::vector<int>& nums, const std::vector<int>& pattern) {
        int m = std::ssize(pattern), count = 0;
        std::vector<int> border(m);
        for (int i = 1, k = 0; i < m; ++i) {
            while (k > 0 && pattern[i] != pattern[k]) k = border[k - 1];
            if (pattern[i] == pattern[k]) ++k;
            border[i] = k;
        }
        for (int i = 1, k = 0; i < std::ssize(nums); ++i) {
            int sign = (nums[i] > nums[i - 1]) - (nums[i] < nums[i - 1]);
            while (k > 0 && (k == m || sign != pattern[k])) k = border[k - 1];
            if (sign == pattern[k]) ++k;
            if (k == m) ++count;
        }
        return count;
    }
};
