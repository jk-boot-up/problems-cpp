#pragma once

#include <utility>
#include <vector>

class PascalsTriangle {
public:
    std::vector<std::vector<int>> generate(int numRows) {
        std::vector<std::vector<int>> rows;
        for (int i = 0; i < numRows; ++i) {
            std::vector<int> row;
            for (int j = 0; j <= i; ++j) {
                row.push_back(j == 0 || j == i ? 1 : rows[i - 1][j - 1] + rows[i - 1][j]);
            }
            rows.push_back(std::move(row));
        }
        return rows;
    }
};
