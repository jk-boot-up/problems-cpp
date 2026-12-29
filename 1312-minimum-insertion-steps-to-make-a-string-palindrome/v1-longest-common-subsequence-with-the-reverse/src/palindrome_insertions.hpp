#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class PalindromeInsertions {
public:
    int minInsertions(const std::string& s) {
        int n = std::ssize(s);
        std::vector<std::vector<int>> common(n + 1, std::vector<int>(n + 1));
        for (int i = 1; i <= n; ++i) {
            for (int j = 1; j <= n; ++j) {
                if (s[i - 1] == s[n - j]) common[i][j] = common[i - 1][j - 1] + 1;
                else common[i][j] = std::max(common[i - 1][j], common[i][j - 1]);
            }
        }
        return n - common[n][n];
    }
};
