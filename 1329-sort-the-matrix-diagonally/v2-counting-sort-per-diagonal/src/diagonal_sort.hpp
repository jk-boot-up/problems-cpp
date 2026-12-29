#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class DiagonalSort {
public:
    std::vector<std::vector<int>> diagonalSort(std::vector<std::vector<int>> mat) {
        for (int c = 0; c < std::ssize(mat[0]); ++c) sort(mat, 0, c);
        for (int r = 1; r < std::ssize(mat); ++r) sort(mat, r, 0);
        return mat;
    }

private:
    void sort(std::vector<std::vector<int>>& mat, int row, int col) {
        std::vector<int> count(101);
        int length = std::min(static_cast<int>(mat.size()) - row, static_cast<int>(mat[0].size()) - col);
        for (int i = 0; i < length; ++i) ++count[mat[row + i][col + i]];
        for (int i = 0, value = 0; i < length; ++i) {
            while (count[value] == 0) ++value;
            --count[value];
            mat[row + i][col + i] = value;
        }
    }
};
