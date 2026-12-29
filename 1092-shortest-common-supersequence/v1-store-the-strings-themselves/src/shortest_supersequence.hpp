#pragma once

#include <iterator>
#include <string>
#include <utility>
#include <vector>

class ShortestSupersequence {
public:
    std::string shortestCommonSupersequence(const std::string& str1, const std::string& str2) {
        int m = std::ssize(str2);
        std::vector<std::string> above(m + 1);
        for (int j = 0; j <= m; ++j) above[j] = str2.substr(0, j);
        for (int i = 1; i <= std::ssize(str1); ++i) {
            std::vector<std::string> row(m + 1);
            row[0] = str1.substr(0, i);
            for (int j = 1; j <= m; ++j) {
                char a = str1[i - 1], b = str2[j - 1];
                if (a == b) row[j] = above[j - 1] + a;
                else row[j] = std::ssize(above[j]) <= std::ssize(row[j - 1]) ? above[j] + a : row[j - 1] + b;
            }
            above = std::move(row);
        }
        return above[m];
    }
};
