#pragma once

#include <iterator>
#include <vector>

class MatrixRotation {
public:
    bool findRotation(const std::vector<std::vector<int>>& mat, const std::vector<std::vector<int>>& target) {
        int last = std::ssize(mat) - 1;
        bool by0 = true, by90 = true, by180 = true, by270 = true;
        for (int r = 0; r <= last; ++r) {
            for (int c = 0; c <= last; ++c) {
                by0 &= mat[r][c] == target[r][c];
                by90 &= mat[r][c] == target[c][last - r];
                by180 &= mat[r][c] == target[last - r][last - c];
                by270 &= mat[r][c] == target[last - c][r];
            }
        }
        return by0 || by90 || by180 || by270;
    }
};
