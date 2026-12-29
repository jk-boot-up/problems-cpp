#pragma once

#include <iterator>
#include <string>
#include <vector>

class LongestDuplicateSubstring {
public:
    std::string longestDupSubstring(const std::string& s) {
        int n = std::ssize(s), best = 0, start = 0;
        std::vector<int> same(n + 1);
        for (int i = n - 1; i >= 0; --i) {
            for (int j = i + 1; j < n; ++j) {
                same[j] = s[i] == s[j] ? same[j + 1] + 1 : 0;
                if (same[j] > best) {
                    best = same[j];
                    start = i;
                }
            }
        }
        return s.substr(start, best);
    }
};
