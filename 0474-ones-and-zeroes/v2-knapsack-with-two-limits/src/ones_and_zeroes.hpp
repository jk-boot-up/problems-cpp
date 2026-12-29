#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class OnesAndZeroes {
public:
    int findMaxForm(const std::vector<std::string>& strs, int m, int n) {
        std::vector<std::vector<int>> best(m + 1, std::vector<int>(n + 1));
        for (const std::string& s : strs) {
            int zeros = 0;
            for (char c : s)
                if (c == '0') ++zeros;
            int ones = std::ssize(s) - zeros;
            for (int i = m; i >= zeros; --i)
                for (int j = n; j >= ones; --j) best[i][j] = std::max(best[i][j], best[i - zeros][j - ones] + 1);
        }
        return best[m][n];
    }
};
