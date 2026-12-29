#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class ShortestSupersequence {
public:
    std::string shortestCommonSupersequence(const std::string& str1, const std::string& str2) {
        int i = std::ssize(str1), j = std::ssize(str2);
        std::vector<std::vector<int>> lcs(i + 1, std::vector<int>(j + 1));
        for (int a = 1; a <= i; ++a) {
            for (int b = 1; b <= j; ++b) {
                lcs[a][b] = str1[a - 1] == str2[b - 1] ? lcs[a - 1][b - 1] + 1 : std::max(lcs[a - 1][b], lcs[a][b - 1]);
            }
        }
        std::string out;  // built from the end
        while (i > 0 && j > 0) {
            if (str1[i - 1] == str2[j - 1]) {
                out += str1[--i];
                --j;
            } else if (lcs[i - 1][j] >= lcs[i][j - 1]) {
                out += str1[--i];
            } else {
                out += str2[--j];
            }
        }
        std::reverse(out.begin(), out.end());
        return str1.substr(0, i) + str2.substr(0, j) + out;
    }
};
