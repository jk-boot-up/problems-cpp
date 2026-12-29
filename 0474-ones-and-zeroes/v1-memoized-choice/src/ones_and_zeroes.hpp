#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <string>
#include <vector>

class OnesAndZeroes {
    std::vector<std::vector<int>> weight;
    std::vector<std::vector<std::vector<std::optional<int>>>> memo;

public:
    int findMaxForm(const std::vector<std::string>& strs, int m, int n) {
        weight = std::vector<std::vector<int>>(strs.size(), std::vector<int>(2));
        for (int i = 0; i < std::ssize(strs); ++i)
            for (char c : strs[i]) ++weight[i][c - '0'];
        memo = std::vector<std::vector<std::vector<std::optional<int>>>>(
            strs.size(), std::vector<std::vector<std::optional<int>>>(m + 1, std::vector<std::optional<int>>(n + 1)));
        return best(0, m, n);
    }

private:
    int best(int i, int zeros, int ones) {
        if (i == std::ssize(weight)) return 0;
        if (memo[i][zeros][ones].has_value()) return *memo[i][zeros][ones];
        int result = best(i + 1, zeros, ones);
        if (weight[i][0] <= zeros && weight[i][1] <= ones)
            result = std::max(result, 1 + best(i + 1, zeros - weight[i][0], ones - weight[i][1]));
        memo[i][zeros][ones] = result;
        return result;
    }
};
