#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

class MergeStones {
    static constexpr int NONE = 1'000'000;
    std::vector<int> prefix;
    std::vector<std::vector<std::vector<std::optional<int>>>> memo;
    int k = 0;

public:
    int mergeStones(const std::vector<int>& stones, int k) {
        int n = std::ssize(stones);
        this->k = k;
        prefix = std::vector<int>(n + 1);
        for (int i = 0; i < n; ++i) prefix[i + 1] = prefix[i] + stones[i];
        memo = std::vector<std::vector<std::vector<std::optional<int>>>>(
            n, std::vector<std::vector<std::optional<int>>>(n, std::vector<std::optional<int>>(k + 1)));
        int cost = piles(0, n - 1, 1);
        return cost >= NONE ? -1 : cost;
    }

private:
    int piles(int i, int j, int m) {
        if (i == j) return m == 1 ? 0 : NONE;
        if (m > j - i + 1) return NONE;
        if (memo[i][j][m].has_value()) return *memo[i][j][m];
        int best = NONE;
        if (m == 1) best = std::min(NONE, piles(i, j, k) + prefix[j + 1] - prefix[i]);
        else
            for (int mid = i; mid < j; mid += k - 1) best = std::min(best, piles(i, mid, 1) + piles(mid + 1, j, m - 1));
        memo[i][j][m] = best;
        return best;
    }
};
