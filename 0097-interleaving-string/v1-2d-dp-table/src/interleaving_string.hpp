#pragma once

#include <iterator>
#include <string>
#include <vector>

class InterleavingString {
public:
    bool isInterleave(const std::string& s1, const std::string& s2, const std::string& s3) {
        int m = std::ssize(s1), n = std::ssize(s2);
        if (m + n != std::ssize(s3)) return false;
        std::vector<std::vector<bool>> ok(m + 1, std::vector<bool>(n + 1));
        ok[0][0] = true;
        for (int i = 0; i <= m; ++i) {
            for (int j = 0; j <= n; ++j) {
                if (i > 0 && ok[i - 1][j] && s1[i - 1] == s3[i + j - 1]) ok[i][j] = true;
                if (j > 0 && ok[i][j - 1] && s2[j - 1] == s3[i + j - 1]) ok[i][j] = true;
            }
        }
        return ok[m][n];
    }
};
