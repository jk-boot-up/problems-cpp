#pragma once

#include <iterator>
#include <queue>
#include <string>
#include <utility>
#include <vector>

class NearestExit {
public:
    int nearestExit(const std::vector<std::string>& maze, const std::vector<int>& entrance) {
        int m = std::ssize(maze), n = std::ssize(maze[0]);
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        std::queue<std::vector<int>> queue;
        queue.push(entrance);
        seen[entrance[0]][entrance[1]] = true;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int steps = 0; !queue.empty(); ++steps) {
            for (int size = std::ssize(queue); size > 0; --size) {
                std::vector<int> c = std::move(queue.front());
                queue.pop();
                bool border = c[0] == 0 || c[1] == 0 || c[0] == m - 1 || c[1] == n - 1;
                if (border && steps > 0) return steps;
                for (const std::vector<int>& d : dirs) {
                    int r = c[0] + d[0], k = c[1] + d[1];
                    if (r >= 0 && r < m && k >= 0 && k < n && maze[r][k] == '.' && !seen[r][k]) {
                        seen[r][k] = true;
                        queue.push({r, k});
                    }
                }
            }
        }
        return -1;
    }
};
