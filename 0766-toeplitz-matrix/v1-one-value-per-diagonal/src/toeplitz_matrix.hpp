#pragma once

#include <iterator>
#include <optional>
#include <vector>

class ToeplitzMatrix {
public:
    bool isToeplitzMatrix(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        std::vector<std::optional<int>> value(m + n - 1);
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                int d = r - c + n - 1;
                if (!value[d].has_value()) value[d] = matrix[r][c];
                else if ((*value[d]) != matrix[r][c]) return false;
            }
        }
        return true;
    }
};
