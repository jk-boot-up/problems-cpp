#pragma once

#include <iterator>
#include <string>
#include <vector>

class ScrambleString {
public:
    bool isScramble(const std::string& s1, const std::string& s2) {
        int n = std::ssize(s1);
        std::vector<std::vector<std::vector<bool>>> ok(n + 1, std::vector<std::vector<bool>>(n, std::vector<bool>(n)));
        for (int length = 1; length <= n; ++length) {
            for (int i = 0; i + length <= n; ++i) {
                for (int j = 0; j + length <= n; ++j) {
                    bool fits = length == 1 && s1[i] == s2[j];
                    for (int k = 1; k < length && !fits; ++k)
                        fits = (ok[k][i][j] && ok[length - k][i + k][j + k]) ||
                               (ok[k][i][j + length - k] && ok[length - k][i + k][j]);
                    ok[length][i][j] = fits;
                }
            }
        }
        return ok[n][0][0];
    }
};
