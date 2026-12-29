#pragma once

#include <vector>

class KnightDialer {
    inline static const std::vector<std::vector<int>> MOVES = {{4, 6}, {6, 8},    {7, 9}, {4, 8}, {0, 3, 9},
                                                               {},     {0, 1, 7}, {2, 6}, {1, 3}, {2, 4}};

    std::vector<std::vector<int>> memo;

public:
    int knightDialer(int n) {
        memo = std::vector<std::vector<int>>(n, std::vector<int>(10));
        long long total = 0;
        for (int d = 0; d < 10; ++d) total += count(d, n - 1);
        return static_cast<int>(total % 1'000'000'007);
    }

private:
    int count(int d, int jumps) {
        if (jumps == 0) return 1;
        if (memo[jumps][d] > 0) return memo[jumps][d];
        long long sum = 0;
        for (int to : MOVES[d]) sum += count(to, jumps - 1);
        return memo[jumps][d] = static_cast<int>(sum % 1'000'000'007);
    }
};
