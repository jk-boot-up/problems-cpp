#pragma once

#include <iterator>
#include <string>
#include <vector>

class CountUnguarded {
public:
    int countUnguarded(int m, int n, const std::vector<std::vector<int>>& guards,
                       const std::vector<std::vector<int>>& walls) {
        std::vector<std::string> grid(m, std::string(n, '\0'));
        for (const std::vector<int>& g : guards) grid[g[0]][g[1]] = 'G';
        for (const std::vector<int>& w : walls) grid[w[0]][w[1]] = 'W';
        int free = m * n - std::ssize(guards) - std::ssize(walls);
        std::vector<std::vector<int>> directions = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        for (const std::vector<int>& g : guards) {
            for (const std::vector<int>& d : directions) {
                for (int r = g[0] + d[0], c = g[1] + d[1]; r >= 0 && c >= 0 && r < m && c < n; r += d[0], c += d[1]) {
                    if (grid[r][c] == 'G' || grid[r][c] == 'W') break;
                    if (grid[r][c] == 0) --free;
                    grid[r][c] = 's';
                }
            }
        }
        return free;
    }
};
