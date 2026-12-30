#pragma once

#include <climits>
#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class SpreadingFire {
public:
    int maximumMinutes(const std::vector<std::vector<int>>& grid) {
        int cells = std::ssize(grid) * std::ssize(grid[0]);
        std::vector<std::vector<int>> fire = fireTimes(grid);
        if (arrives(grid, fire, cells)) return 1'000'000'000;
        int lo = -1, hi = cells - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (arrives(grid, fire, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

private:
    std::vector<std::vector<int>> fireTimes(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> time(m, std::vector<int>(n));
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                time[r][c] = grid[r][c] == 1 ? 0 : INT_MAX;
                if (grid[r][c] == 1) queue.push({r, c});
            }
        }
        while (!queue.empty()) {
            std::vector<int> cell = std::move(queue.front());
            queue.pop();
            for (int d = 0; d < 4; ++d) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || time[r][c] != INT_MAX) continue;
                time[r][c] = time[cell[0]][cell[1]] + 1;
                queue.push({r, c});
            }
        }
        return time;
    }

    bool arrives(const std::vector<std::vector<int>>& grid, const std::vector<std::vector<int>>& fire, int wait) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        seen[0][0] = true;
        std::queue<std::vector<int>> queue;
        queue.push({0, 0, wait});
        while (!queue.empty()) {
            std::vector<int> cell = std::move(queue.front());
            queue.pop();
            int now = cell[2] + 1;
            for (int d = 0; d < 4; ++d) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || seen[r][c]) continue;
                if (r == m - 1 && c == n - 1 && now <= fire[r][c]) return true;
                if (now >= fire[r][c]) continue;
                seen[r][c] = true;
                queue.push({r, c, now});
            }
        }
        return false;
    }
};
