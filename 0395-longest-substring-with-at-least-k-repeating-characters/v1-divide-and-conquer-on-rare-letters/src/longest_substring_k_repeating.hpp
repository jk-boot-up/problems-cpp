#pragma once

#include <algorithm>
#include <string>
#include <vector>

class LongestSubstringKRepeating {
public:
    int longestSubstring(const std::string& s, int k) { return solve(s, 0, static_cast<int>(s.size()), k); }

private:
    int solve(const std::string& s, int lo, int hi, int k) {
        if (hi - lo < k) return 0;
        std::vector<int> count(26);
        for (int i = lo; i < hi; ++i) ++count[s[i] - 'a'];
        int best = 0, start = lo;
        bool split = false;
        for (int i = lo; i < hi; ++i) {
            if (count[s[i] - 'a'] < k) {
                split = true;
                best = std::max(best, solve(s, start, i, k));
                start = i + 1;
            }
        }
        if (!split) return hi - lo;
        return std::max(best, solve(s, start, hi, k));
    }
};
