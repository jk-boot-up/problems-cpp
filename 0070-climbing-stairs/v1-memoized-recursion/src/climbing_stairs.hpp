#pragma once

#include <vector>

class ClimbingStairs {
public:
    int climbStairs(int n) {
        std::vector<int> memo(n + 1);
        return ways(n, memo);
    }

private:
    int ways(int n, std::vector<int>& memo) {
        if (n <= 1) return 1;
        if (memo[n] == 0) memo[n] = ways(n - 1, memo) + ways(n - 2, memo);
        return memo[n];
    }
};
