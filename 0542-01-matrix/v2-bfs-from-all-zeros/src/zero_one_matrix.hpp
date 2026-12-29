#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class ZeroOneMatrix {
public:
    std::vector<std::vector<int>> updateMatrix(const std::vector<std::vector<int>>& mat) {
        int m = std::ssize(mat), n = std::ssize(mat[0]);
        std::vector<std::vector<int>> d(m, std::vector<int>(n));
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                d[r][c] = mat[r][c] == 0 ? 0 : -1;
                if (d[r][c] == 0) queue.push({r, c});
            }
        }
        std::vector<int> step = {0, 1, 0, -1, 0};
        while (!queue.empty()) {
            std::vector<int> q = std::move(queue.front());
            queue.pop();
            for (int i = 0; i < 4; ++i) {
                int r = q[0] + step[i], c = q[1] + step[i + 1];
                if (r < 0 || c < 0 || r == m || c == n || d[r][c] >= 0) continue;
                d[r][c] = d[q[0]][q[1]] + 1;
                queue.push({r, c});
            }
        }
        return d;
    }
};
