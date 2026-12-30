#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class Search2DMatrix {
public:
    bool searchMatrix(const std::vector<std::vector<int>>& matrix, int target) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), lo = 0, hi = m * n - 1;
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi);
            int v = matrix[mid / n][mid % n];
            if (v == target) return true;
            if (v < target) lo = mid + 1;
            else hi = mid - 1;
        }
        return false;
    }
};
