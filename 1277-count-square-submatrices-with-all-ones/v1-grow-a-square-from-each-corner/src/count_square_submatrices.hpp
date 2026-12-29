#pragma once

#include <iterator>
#include <vector>

class CountSquareSubmatrices {
public:
    int countSquares(const std::vector<std::vector<int>>& matrix) {
        int total = 0;
        for (int r = 0; r < std::ssize(matrix); ++r)
            for (int c = 0; c < std::ssize(matrix[0]); ++c)
                for (int k = 0; border(matrix, r, c, k); ++k) ++total;
        return total;
    }

private:
    bool border(const std::vector<std::vector<int>>& a, int r, int c, int k) {
        if (r + k >= std::ssize(a) || c + k >= std::ssize(a[0])) return false;
        for (int i = 0; i <= k; ++i)
            if (a[r + k][c + i] == 0 || a[r + i][c + k] == 0) return false;
        return true;
    }
};
