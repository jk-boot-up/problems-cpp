#pragma once

#include <algorithm>
#include <iterator>
#include <set>
#include <vector>

class BiggestRhombusSums {
public:
    std::vector<int> getBiggestThree(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::set<int> best;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                for (int s = 0; s <= std::min({r, m - 1 - r, c, n - 1 - c}); ++s) {
                    int sum = s == 0 ? grid[r][c] : 0;
                    for (int i = 0; i < s; ++i) {
                        sum += grid[r - s + i][c + i] + grid[r + i][c + s - i];
                        sum += grid[r + s - i][c - i] + grid[r - i][c - s + i];
                    }
                    best.insert(sum);
                    if (best.size() > 3) best.erase(best.begin());
                }
            }
        }
        return {best.rbegin(), best.rend()};
    }
};
