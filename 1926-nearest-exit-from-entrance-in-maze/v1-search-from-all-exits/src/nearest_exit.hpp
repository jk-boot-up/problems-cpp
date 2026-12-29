#pragma once

#include <iterator>
#include <queue>
#include <string>
#include <vector>

class NearestExit {
public:
    int nearestExit(const std::vector<std::string>& maze, const std::vector<int>& entrance) {
        int m = std::ssize(maze), n = std::ssize(maze[0]), goal = entrance[0] * n + entrance[1];
        std::vector<int> distance(m * n, -1);
        std::queue<int> queue;
        for (int i = 0; i < m * n; ++i) {
            int r = i / n, c = i % n;
            bool border = r == 0 || c == 0 || r == m - 1 || c == n - 1;
            if (!border || maze[r][c] == '+' || i == goal) continue;
            distance[i] = 0;
            queue.push(i);
        }
        while (!queue.empty()) {
            int cell = queue.front();
            queue.pop();
            for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == m || c == n || maze[r][c] == '+' || distance[r * n + c] >= 0) continue;
                distance[r * n + c] = distance[cell] + 1;
                queue.push(r * n + c);
            }
        }
        return distance[goal];
    }
};
