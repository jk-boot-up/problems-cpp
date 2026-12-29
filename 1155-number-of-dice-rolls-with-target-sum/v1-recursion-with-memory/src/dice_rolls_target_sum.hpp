#pragma once

#include <optional>
#include <vector>

class DiceRollsTargetSum {
public:
    int numRollsToTarget(int n, int k, int target) {
        std::vector<std::vector<std::optional<int>>> memo(n + 1, std::vector<std::optional<int>>(target + 1));
        return count(n, k, target, memo);
    }

private:
    int count(int dice, int k, int rest, std::vector<std::vector<std::optional<int>>>& memo) {
        if (rest < 0) return 0;
        if (dice == 0) return rest == 0 ? 1 : 0;
        if (memo[dice][rest].has_value()) return *memo[dice][rest];
        int ways = 0;
        for (int face = 1; face <= k; ++face) ways = (ways + count(dice - 1, k, rest - face, memo)) % 1'000'000'007;
        memo[dice][rest] = ways;
        return ways;
    }
};
