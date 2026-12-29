#pragma once

#include <vector>

class PascalsTriangleII {
public:
    std::vector<int> getRow(int rowIndex) {
        std::vector<int> row;
        long long value = 1;
        row.push_back(1);
        for (int c = 1; c <= rowIndex; ++c) {
            value = value * (rowIndex - c + 1) / c;
            row.push_back(static_cast<int>(value));
        }
        return row;
    }
};
