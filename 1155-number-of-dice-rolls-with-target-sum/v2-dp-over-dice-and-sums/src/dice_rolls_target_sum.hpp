#pragma once

#include <utility>
#include <vector>

class DiceRollsTargetSum {
    static constexpr int MOD = 1'000'000'007;

public:
    int numRollsToTarget(int n, int k, int target) {
        std::vector<int> ways(target + 1);
        ways[0] = 1;
        for (int d = 1; d <= n; ++d) {
            std::vector<int> next(target + 1);
            for (int s = 1; s <= target; ++s)
                for (int f = 1; f <= k && f <= s; ++f) next[s] = (next[s] + ways[s - f]) % MOD;
            ways = std::move(next);
        }
        return ways[target];
    }
};
