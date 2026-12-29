#pragma once

#include <vector>

class Tribonacci {
public:
    int tribonacci(int n) {
        std::vector<int> memo(n + 1);
        return value(n, memo);
    }

private:
    int value(int n, std::vector<int>& memo) {
        if (n < 2) return n;
        if (n == 2) return 1;
        if (memo[n] == 0) memo[n] = value(n - 1, memo) + value(n - 2, memo) + value(n - 3, memo);
        return memo[n];
    }
};
