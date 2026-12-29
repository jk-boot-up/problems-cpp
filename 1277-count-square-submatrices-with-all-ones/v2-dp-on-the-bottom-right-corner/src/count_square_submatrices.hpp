#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class CountSquareSubmatrices {
public:
    int countSquares(const std::vector<std::vector<int>>& matrix) {
        int n = std::ssize(matrix[0]), total = 0;
        std::vector<int> side(n + 1);
        for (const std::vector<int>& row : matrix) {
            int diagonal = 0;
            for (int c = 1; c <= n; ++c) {
                int above = side[c];
                side[c] = row[c - 1] == 0 ? 0 : 1 + std::min(diagonal, std::min(above, side[c - 1]));
                total += side[c];
                diagonal = above;
            }
        }
        return total;
    }
};
