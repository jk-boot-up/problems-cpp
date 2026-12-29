#pragma once

#include <utility>
#include <vector>

class PascalsTriangleII {
public:
    std::vector<int> getRow(int rowIndex) {
        std::vector<std::vector<int>> rows;
        for (int r = 0; r <= rowIndex; ++r) {
            std::vector<int> row;
            for (int c = 0; c <= r; ++c) row.push_back(c == 0 || c == r ? 1 : rows[r - 1][c - 1] + rows[r - 1][c]);
            rows.push_back(std::move(row));
        }
        return rows[rowIndex];
    }
};
