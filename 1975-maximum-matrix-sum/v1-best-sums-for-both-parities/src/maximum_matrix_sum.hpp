#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class MaximumMatrixSum {
public:
    long long maxMatrixSum(const std::vector<std::vector<int>>& matrix) {
        long long even = 0, odd = LLONG_MIN / 2;
        for (const std::vector<int>& row : matrix) {
            for (int x : row) {
                long long nextEven = std::max(even + x, odd - x);
                odd = std::max(odd + x, even - x);
                even = nextEven;
            }
        }
        return even;
    }
};
