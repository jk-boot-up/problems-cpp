#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class LuckyNumbers {
public:
    std::vector<int> luckyNumbers(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        std::vector<int> rowMin(m);
        std::vector<int> colMax(n);
        std::fill(rowMin.begin(), rowMin.end(), INT_MAX);
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                rowMin[r] = std::min(rowMin[r], matrix[r][c]);
                colMax[c] = std::max(colMax[c], matrix[r][c]);
            }
        }
        std::vector<int> lucky;
        for (int min : rowMin)
            for (int max : colMax)
                if (min == max) lucky.push_back(min);
        return lucky;
    }
};
