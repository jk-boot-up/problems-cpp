#pragma once

#include <iterator>
#include <vector>

class PacificAtlanticWaterFlow {
public:
    std::vector<std::vector<int>> pacificAtlantic(const std::vector<std::vector<int>>& heights) {
        std::vector<std::vector<int>> out;
        for (int r = 0; r < std::ssize(heights); ++r)
            for (int c = 0; c < std::ssize(heights[0]); ++c) {
                std::vector<std::vector<bool>> seen(heights.size(), std::vector<bool>(heights[0].size()));
                if (flow(heights, r, c, seen) == 3) out.push_back({r, c});
            }
        return out;
    }

private:
    int flow(const std::vector<std::vector<int>>& h, int r, int c, std::vector<std::vector<bool>>& seen) {
        seen[r][c] = true;
        int oceans = r == 0 || c == 0 ? 1 : 0;
        if (r == std::ssize(h) - 1 || c == std::ssize(h[0]) - 1) oceans |= 2;
        for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
            int a = r + d[0], b = c + d[1];
            if (a < 0 || b < 0 || a == std::ssize(h) || b == std::ssize(h[0]) || seen[a][b] || h[a][b] > h[r][c])
                continue;
            oceans |= flow(h, a, b, seen);
        }
        return oceans;
    }
};
