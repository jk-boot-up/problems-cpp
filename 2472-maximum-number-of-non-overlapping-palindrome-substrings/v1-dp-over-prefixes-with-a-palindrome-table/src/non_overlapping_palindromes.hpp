#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class NonOverlappingPalindromes {
public:
    int maxPalindromes(const std::string& s, int k) {
        int n = std::ssize(s);
        std::vector<std::vector<bool>> pal(n, std::vector<bool>(n));
        std::vector<int> best(n + 1);
        for (int j = 0; j < n; ++j) {
            best[j + 1] = best[j];
            for (int i = j; i >= 0; --i) {
                pal[i][j] = s[i] == s[j] && (j - i < 2 || pal[i + 1][j - 1]);
                if (pal[i][j] && j - i + 1 >= k) best[j + 1] = std::max(best[j + 1], best[i] + 1);
            }
        }
        return best[n];
    }
};
