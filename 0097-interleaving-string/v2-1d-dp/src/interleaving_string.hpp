#pragma once

#include <iterator>
#include <string>
#include <vector>

class InterleavingString {
public:
    bool isInterleave(const std::string& s1, const std::string& s2, const std::string& s3) {
        int m = std::ssize(s1), n = std::ssize(s2);
        if (m + n != std::ssize(s3)) return false;
        std::vector<bool> ok(n + 1);
        for (int i = 0; i <= m; ++i) {
            for (int j = 0; j <= n; ++j) {
                if (i == 0 && j == 0) ok[j] = true;
                else {
                    bool fromS1 = i > 0 && ok[j] && s1[i - 1] == s3[i + j - 1];
                    bool fromS2 = j > 0 && ok[j - 1] && s2[j - 1] == s3[i + j - 1];
                    ok[j] = fromS1 || fromS2;
                }
            }
        }
        return ok[n];
    }
};
