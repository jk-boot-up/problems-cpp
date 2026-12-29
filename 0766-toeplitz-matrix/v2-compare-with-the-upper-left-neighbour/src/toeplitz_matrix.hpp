#pragma once

#include <iterator>
#include <vector>

class ToeplitzMatrix {
public:
    bool isToeplitzMatrix(const std::vector<std::vector<int>>& matrix) {
        for (int r = 1; r < std::ssize(matrix); ++r)
            for (int c = 1; c < std::ssize(matrix[0]); ++c)
                if (matrix[r][c] != matrix[r - 1][c - 1]) return false;
        return true;
    }
};
