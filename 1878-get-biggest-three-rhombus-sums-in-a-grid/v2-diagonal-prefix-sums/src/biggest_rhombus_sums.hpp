#pragma once

#include <algorithm>
#include <iterator>
#include <set>
#include <vector>

class BiggestRhombusSums {
public:
    std::vector<int> getBiggestThree(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> down(m + 1, std::vector<int>(n + 2)), up(m + 1, std::vector<int>(n + 2));
        for (int r = 1; r <= m; ++r) {
            for (int c = 1; c <= n; ++c) {
                down[r][c] = down[r - 1][c - 1] + grid[r - 1][c - 1];
                up[r][c] = up[r - 1][c + 1] + grid[r - 1][c - 1];
            }
        }
        std::set<int> best;
        for (int r = 1; r <= m; ++r) {
            for (int c = 1; c <= n; ++c) {
                add(best, grid[r - 1][c - 1]);
                for (int s = 1; s < std::min({r, m - r + 1, c, n - c + 1}); ++s) {
                    int sum = down[r][c + s] - down[r - s][c]    // top to right, without the top
                              + down[r + s][c] - down[r][c - s]  // left to bottom, without the left
                              + up[r][c - s] - up[r - s][c]      // top to left, without the top
                              + up[r + s][c] - up[r][c + s]      // right to bottom, without the right
                              + grid[r - s - 1][c - 1] - grid[r + s - 1][c - 1];
                    add(best, sum);
                }
            }
        }
        return {best.rbegin(), best.rend()};
    }

private:
    void add(std::set<int>& best, int sum) {
        best.insert(sum);
        if (best.size() > 3) best.erase(best.begin());
    }
};
