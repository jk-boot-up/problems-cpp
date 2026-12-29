#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <vector>

class AsFarFromLand {
public:
    int maxDistance(const std::vector<std::vector<int>>& grid) {
        std::vector<std::vector<int>> land;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid); ++c)
                if (grid[r][c] == 1) land.push_back({r, c});
        if (land.empty()) return -1;
        int best = -1;
        for (int r = 0; r < std::ssize(grid); ++r) {
            for (int c = 0; c < std::ssize(grid); ++c) {
                if (grid[r][c] == 1) continue;
                int nearest = INT_MAX;
                for (const std::vector<int>& cell : land)
                    nearest = std::min(nearest, std::abs(cell[0] - r) + std::abs(cell[1] - c));
                best = std::max(best, nearest);
            }
        }
        return best;
    }
};
