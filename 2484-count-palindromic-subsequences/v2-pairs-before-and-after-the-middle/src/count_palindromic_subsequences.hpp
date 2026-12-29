#pragma once

#include <iterator>
#include <string>
#include <vector>

class CountPalindromicSubsequences {
public:
    int countPalindromes(const std::string& s) {
        long long mod = 1'000'000'007, total = 0;
        std::vector<std::vector<long long>> before(10, std::vector<long long>(10));
        std::vector<std::vector<long long>> after(10, std::vector<long long>(10));
        std::vector<long long> left(10);
        std::vector<long long> right(10);
        for (int i = std::ssize(s) - 1; i >= 0; --i) {
            int d = s[i] - '0';
            for (int e = 0; e < 10; ++e) after[d][e] += right[e];
            ++right[d];
        }
        for (char ch : s) {
            int d = ch - '0';
            --right[d];
            for (int e = 0; e < 10; ++e) after[d][e] -= right[e];
            for (int a = 0; a < 10; ++a)
                for (int b = 0; b < 10; ++b) total = (total + before[a][b] * after[b][a] % mod) % mod;
            for (int e = 0; e < 10; ++e) before[e][d] += left[e];
            ++left[d];
        }
        return static_cast<int>(total);
    }
};
