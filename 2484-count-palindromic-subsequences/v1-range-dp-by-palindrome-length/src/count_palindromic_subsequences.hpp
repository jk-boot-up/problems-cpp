#pragma once

#include <iterator>
#include <string>
#include <utility>
#include <vector>

class CountPalindromicSubsequences {
public:
    int countPalindromes(const std::string& s) {
        int n = std::ssize(s);
        long long mod = 1'000'000'007;
        std::vector<std::vector<long long>> inner(
            n + 2, std::vector<long long>(n + 2));  // palindromes of the previous length in s[i..j], 1-based
        for (int i = 1; i <= n; ++i)
            for (int j = i; j <= n; ++j) inner[i][j] = j - i + 1;
        for (int length = 3; length <= 5; length += 2) {
            std::vector<std::vector<long long>> next(n + 2, std::vector<long long>(n + 2));
            for (int i = n; i >= 1; --i) {
                for (int j = i + 1; j <= n; ++j) {
                    next[i][j] = next[i + 1][j] + next[i][j - 1] - next[i + 1][j - 1];
                    if (s[i - 1] == s[j - 1]) next[i][j] += inner[i + 1][j - 1];
                    next[i][j] = (next[i][j] % mod + mod) % mod;
                }
            }
            inner = std::move(next);
        }
        return static_cast<int>(inner[1][n]);
    }
};
