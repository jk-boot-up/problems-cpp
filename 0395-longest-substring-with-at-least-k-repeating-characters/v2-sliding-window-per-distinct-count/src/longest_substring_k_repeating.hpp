#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LongestSubstringKRepeating {
public:
    int longestSubstring(const std::string& s, int k) {
        int best = 0, n = std::ssize(s);
        for (int target = 1; target <= 26; ++target) {
            std::vector<int> count(26);
            int distinct = 0, atLeastK = 0;
            for (int lo = 0, hi = 0; hi < n; ++hi) {
                int c = s[hi] - 'a';
                if (count[c]++ == 0) ++distinct;
                if (count[c] == k) ++atLeastK;
                while (distinct > target) {
                    int d = s[lo++] - 'a';
                    if (count[d]-- == k) --atLeastK;
                    if (count[d] == 0) --distinct;
                }
                if (distinct == target && atLeastK == target) best = std::max(best, hi - lo + 1);
            }
        }
        return best;
    }
};
