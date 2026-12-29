#pragma once

#include <cstdlib>
#include <vector>

class DetectSquares {
    std::vector<std::vector<int>> at = std::vector<std::vector<int>>(1001, std::vector<int>(1001));

public:
    DetectSquares() {}

    void add(const std::vector<int>& point) { ++at[point[0]][point[1]]; }

    int count(const std::vector<int>& point) {
        int x = point[0], y = point[1], total = 0;
        for (int y2 = 0; y2 <= 1000; ++y2) {
            int side = std::abs(y2 - y);
            if (side == 0 || at[x][y2] == 0) continue;
            if (x >= side) total += at[x][y2] * at[x - side][y] * at[x - side][y2];
            if (x + side <= 1000) total += at[x][y2] * at[x + side][y] * at[x + side][y2];
        }
        return total;
    }
};
