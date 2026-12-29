#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

class ZeroOneMatrix {
public:
    std::vector<std::vector<int>> updateMatrix(const std::vector<std::vector<int>>& mat) {
        std::vector<std::vector<int>> d(mat.size(), std::vector<int>(mat[0].size()));
        for (int r = 0; r < std::ssize(mat); ++r)
            for (int c = 0; c < std::ssize(mat[0]); ++c) d[r][c] = nearest(mat, r, c);
        return d;
    }

private:
    int nearest(const std::vector<std::vector<int>>& mat, int r0, int c0) {
        std::vector<std::vector<bool>> seen(mat.size(), std::vector<bool>(mat[0].size()));
        std::queue<std::vector<int>> queue;
        queue.push({r0, c0, 0});
        while (true) {
            std::vector<int> q = std::move(queue.front());
            queue.pop();
            int r = q[0], c = q[1];
            if (r < 0 || c < 0 || r == std::ssize(mat) || c == std::ssize(mat[0]) || seen[r][c]) continue;
            if (mat[r][c] == 0) return q[2];
            seen[r][c] = true;
            queue.push({r + 1, c, q[2] + 1});
            queue.push({r - 1, c, q[2] + 1});
            queue.push({r, c + 1, q[2] + 1});
            queue.push({r, c - 1, q[2] + 1});
        }
    }
};
