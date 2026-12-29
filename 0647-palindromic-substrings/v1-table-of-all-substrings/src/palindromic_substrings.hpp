#pragma once

#include <iterator>
#include <string>
#include <vector>

class PalindromicSubstrings {
public:
    int countSubstrings(const std::string& s) {
        int n = std::ssize(s), count = 0;
        std::vector<std::vector<bool>> pal(n, std::vector<bool>(n));
        for (int i = n - 1; i >= 0; --i) {
            for (int j = i; j < n; ++j) {
                pal[i][j] = s[i] == s[j] && (j - i < 3 || pal[i + 1][j - 1]);
                if (pal[i][j]) ++count;
            }
        }
        return count;
    }
};
