#pragma once

#include <algorithm>
#include <utility>
#include <vector>

class EqualGcdSubsequences {
public:
    int subsequencePairCount(const std::vector<int>& nums) {
        int mod = 1'000'000'007, max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<std::vector<int>> ways(max + 1, std::vector<int>(max + 1));
        ways[0][0] = 1;
        for (int x : nums) {
            std::vector<int> g(max + 1);
            for (int a = 0; a <= max; ++a) g[a] = gcd(a, x);
            std::vector<std::vector<int>> next(max + 1);
            for (int a = 0; a <= max; ++a) next[a] = ways[a];
            for (int a = 0; a <= max; ++a) {
                for (int b = 0; b <= max; ++b) {
                    int w = ways[a][b];
                    if (w == 0) continue;
                    next[g[a]][b] = (next[g[a]][b] + w) % mod;
                    next[a][g[b]] = (next[a][g[b]] + w) % mod;
                }
            }
            ways = std::move(next);
        }
        long long total = 0;
        for (int d = 1; d <= max; ++d) total += ways[d][d];
        return static_cast<int>(total % mod);
    }

private:
    int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }
};
