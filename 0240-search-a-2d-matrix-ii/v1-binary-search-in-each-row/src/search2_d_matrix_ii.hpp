#pragma once

#include <algorithm>
#include <vector>

class Search2DMatrixII {
public:
    bool searchMatrix(const std::vector<std::vector<int>>& matrix, int target) {
        for (const std::vector<int>& row : matrix) {
            if (row[0] > target) return false;
            if (std::binary_search(row.begin(), row.end(), target)) return true;
        }
        return false;
    }
};
