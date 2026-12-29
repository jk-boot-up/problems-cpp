#pragma once

#include <optional>
#include <vector>

class CombinationSumIV {
public:
    int combinationSum4(const std::vector<int>& nums, int target) {
        std::vector<std::optional<int>> memo(target + 1);
        return count(nums, target, memo);
    }

private:
    int count(const std::vector<int>& nums, int rest, std::vector<std::optional<int>>& memo) {
        if (rest == 0) return 1;
        if (memo[rest].has_value()) return *memo[rest];
        unsigned ways = 0;  // may wrap around for branches that are too large to be asked for
        for (int x : nums)
            if (x <= rest) ways += count(nums, rest - x, memo);
        return *(memo[rest] = static_cast<int>(ways));
    }
};
