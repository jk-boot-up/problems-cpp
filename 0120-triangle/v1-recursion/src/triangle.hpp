#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class Triangle {
public:
    int minimumTotal(const std::vector<std::vector<int>>& triangle) { return best(triangle, 0, 0); }

private:
    int best(const std::vector<std::vector<int>>& triangle, int row, int i) {
        if (row == std::ssize(triangle)) return 0;
        return triangle[row][i] + std::min(best(triangle, row + 1, i), best(triangle, row + 1, i + 1));
    }
};
