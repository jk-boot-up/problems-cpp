#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class LongestIncreasingPath {
public:
    int longestIncreasingPath(const std::vector<std::vector<int>>& matrix) {
        int best = 0;
        for (int r = 0; r < std::ssize(matrix); ++r)
            for (int c = 0; c < std::ssize(matrix[0]); ++c) best = std::max(best, longest(matrix, r, c, LLONG_MIN));
        return best;
    }

private:
    int longest(const std::vector<std::vector<int>>& matrix, int r, int c, long long previous) {
        if (r < 0 || c < 0 || r == std::ssize(matrix) || c == std::ssize(matrix[0]) || matrix[r][c] <= previous)
            return 0;
        int value = matrix[r][c];
        int vertical = std::max(longest(matrix, r - 1, c, value), longest(matrix, r + 1, c, value));
        int horizontal = std::max(longest(matrix, r, c - 1, value), longest(matrix, r, c + 1, value));
        return 1 + std::max(vertical, horizontal);
    }
};
