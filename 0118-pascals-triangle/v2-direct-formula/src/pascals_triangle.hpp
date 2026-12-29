#pragma once

#include <utility>
#include <vector>

class PascalsTriangle {
public:
    std::vector<std::vector<int>> generate(int numRows) {
        std::vector<std::vector<int>> triangle;
        for (int n = 0; n < numRows; ++n) {
            std::vector<int> row = {1};
            long long value = 1;
            for (int k = 1; k <= n; ++k) {
                value = value * (n - k + 1) / k;
                row.push_back(static_cast<int>(value));
            }
            triangle.push_back(std::move(row));
        }
        return triangle;
    }
};
