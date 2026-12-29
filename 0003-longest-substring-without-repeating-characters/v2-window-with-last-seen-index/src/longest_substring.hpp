#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LongestSubstring {
public:
    int lengthOfLongestSubstring(const std::string& s) {
        std::vector<int> last(128, -1);
        int left = 0, best = 0;
        for (int right = 0; right < std::ssize(s); ++right) {
            char c = s[right];
            if (last[c] >= left) {
                left = last[c] + 1;
            }
            last[c] = right;
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
