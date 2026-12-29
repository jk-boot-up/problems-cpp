#pragma once

#include <deque>
#include <iterator>
#include <utility>
#include <vector>

class PacificAtlanticWaterFlow {
public:
    std::vector<std::vector<int>> pacificAtlantic(const std::vector<std::vector<int>>& heights) {
        int m = std::ssize(heights), n = std::ssize(heights[0]);
        std::vector<std::vector<bool>> pac(m, std::vector<bool>(n));
        std::vector<std::vector<bool>> atl(m, std::vector<bool>(n));
        std::deque<std::vector<int>> pq;
        std::deque<std::vector<int>> aq;
        for (int r = 0; r < m; ++r) {
            mark(pac, pq, r, 0);
            mark(atl, aq, r, n - 1);
        }
        for (int c = 0; c < n; ++c) {
            mark(pac, pq, 0, c);
            mark(atl, aq, m - 1, c);
        }
        bfs(heights, pac, pq);
        bfs(heights, atl, aq);
        std::vector<std::vector<int>> out;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (pac[r][c] && atl[r][c]) out.push_back({r, c});
            }
        }
        return out;
    }

private:
    static void mark(std::vector<std::vector<bool>>& seen, std::deque<std::vector<int>>& q, int r, int c) {
        if (!seen[r][c]) {
            seen[r][c] = true;
            q.push_back({r, c});
        }
    }

    static void bfs(const std::vector<std::vector<int>>& h, std::vector<std::vector<bool>>& seen,
                    std::deque<std::vector<int>>& q) {
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!q.empty()) {
            std::vector<int> cell = std::move(q.front());
            q.pop_front();
            for (const std::vector<int>& d : dirs) {
                int r = cell[0] + d[0], c = cell[1] + d[1];
                if (r >= 0 && r < std::ssize(h) && c >= 0 && c < std::ssize(h[0]) && !seen[r][c] &&
                    h[r][c] >= h[cell[0]][cell[1]]) {
                    mark(seen, q, r, c);
                }
            }
        }
    }
};
