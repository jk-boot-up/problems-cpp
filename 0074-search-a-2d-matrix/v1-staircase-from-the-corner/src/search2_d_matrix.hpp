#pragma once

#include <iterator>
#include <vector>

class Search2DMatrix {
public:
    bool searchMatrix(const std::vector<std::vector<int>>& matrix, int target) {
        int r = 0, c = std::ssize(matrix[0]) - 1;
        while (r < std::ssize(matrix) && c >= 0) {
            if (matrix[r][c] == target) return true;
            if (matrix[r][c] > target) --c;
            else ++r;
        }
        return false;
    }
};
