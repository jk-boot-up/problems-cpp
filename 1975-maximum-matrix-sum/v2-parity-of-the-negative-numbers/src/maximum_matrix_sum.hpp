#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <vector>

class MaximumMatrixSum {
public:
    long long maxMatrixSum(const std::vector<std::vector<int>>& matrix) {
        long long sum = 0;
        int smallest = INT_MAX, negative = 0;
        for (const std::vector<int>& row : matrix) {
            for (int x : row) {
                sum += std::abs(x);
                smallest = std::min(smallest, std::abs(x));
                if (x < 0) ++negative;
            }
        }
        return negative % 2 == 0 ? sum : sum - 2LL * smallest;
    }
};
