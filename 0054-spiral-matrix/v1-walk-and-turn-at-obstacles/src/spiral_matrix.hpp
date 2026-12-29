#pragma once

#include <iterator>
#include <vector>

class SpiralMatrix {
public:
    std::vector<int> spiralOrder(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), r = 0, c = 0, dr = 0, dc = 1;
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        std::vector<int> out;
        for (int i = 0; i < m * n; ++i) {
            out.push_back(matrix[r][c]);
            seen[r][c] = true;
            int a = r + dr, b = c + dc;
            if (a < 0 || b < 0 || a == m || b == n || seen[a][b]) {
                int t = dr;
                dr = dc;
                dc = -t;
            }
            r += dr;
            c += dc;
        }
        return out;
    }
};
