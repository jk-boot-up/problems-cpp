#pragma once

#include <iterator>
#include <utility>
#include <vector>

class PaintGridThreeColors {
public:
    int colorTheGrid(int m, int n) {
        std::vector<std::vector<int>> columns;
        std::vector<int> columnCopy(m);
        build(columnCopy, 0, columns);
        int c = std::ssize(columns);
        std::vector<std::vector<bool>> fits(c, std::vector<bool>(c));
        for (int a = 0; a < c; ++a) {
            for (int b = 0; b < c; ++b) {
                fits[a][b] = true;
                for (int r = 0; r < m; ++r) fits[a][b] = fits[a][b] && (columns[a][r] != columns[b][r]);
            }
        }
        std::vector<long long> ways(c, 1);
        for (int column = 1; column < n; ++column) {
            std::vector<long long> next(c);
            for (int a = 0; a < c; ++a) {
                for (int b = 0; b < c; ++b)
                    if (fits[a][b]) next[a] += ways[b];
                next[a] %= 1'000'000'007;
            }
            ways = std::move(next);
        }
        long long total = 0;
        for (long long w : ways) total += w;
        return static_cast<int>(total % 1'000'000'007);
    }

private:
    void build(std::vector<int>& column, int r, std::vector<std::vector<int>>& out) {
        if (r == std::ssize(column)) {
            out.push_back(column);
            return;
        }
        for (int color = 0; color < 3; ++color) {
            if (r > 0 && column[r - 1] == color) continue;
            column[r] = color;
            build(column, r + 1, out);
        }
    }
};
