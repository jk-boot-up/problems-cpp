#pragma once

#include <climits>
#include <iterator>
#include <string>
#include <vector>

class MinimumWindowSubstring {
public:
    std::string minWindow(const std::string& s, const std::string& t) {
        std::vector<int> need(128);
        for (char c : t) ++need[c];
        int missing = std::ssize(t), left = 0, bestStart = 0, bestLen = INT_MAX;
        for (int right = 0; right < std::ssize(s); ++right) {
            if (need[s[right]]-- > 0) --missing;
            while (missing == 0) {
                if (right - left + 1 < bestLen) {
                    bestLen = right - left + 1;
                    bestStart = left;
                }
                if (++need[s[left++]] > 0) ++missing;
            }
        }
        return bestLen == INT_MAX ? "" : s.substr(bestStart, bestLen);
    }
};
