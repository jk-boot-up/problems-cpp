#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class PalindromePartitioningII {
public:
    int minCut(const std::string& s) {
        int n = std::ssize(s);
        std::vector<int> cuts(n + 1);
        for (int i = 0; i <= n; ++i) cuts[i] = i - 1;
        for (int c = 0; c < n; ++c) {
            for (int l = c, r = c; l >= 0 && r < n && s[l] == s[r]; --l, ++r)
                cuts[r + 1] = std::min(cuts[r + 1], cuts[l] + 1);
            for (int l = c, r = c + 1; l >= 0 && r < n && s[l] == s[r]; --l, ++r)
                cuts[r + 1] = std::min(cuts[r + 1], cuts[l] + 1);
        }
        return cuts[n];
    }
};
