#pragma once

#include <iterator>
#include <vector>

class Search2DMatrixII {
public:
    bool searchMatrix(const std::vector<std::vector<int>>& matrix, int target) {
        int r = 0, c = std::ssize(matrix[0]) - 1;
        while (r < std::ssize(matrix) && c >= 0) {
            int v = matrix[r][c];
            if (v == target) return true;
            if (v > target) --c;
            else ++r;
        }
        return false;
    }
};
