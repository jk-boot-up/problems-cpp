#pragma once

#include <cmath>
#include <utility>
#include <vector>

class PaintGridThreeColors {
public:
    int colorTheGrid(int m, int n) {
        int size = static_cast<int>(std::pow(3, m)), mod = 1'000'000'007;
        std::vector<long long> ways(size);  // index: last m colours in base 3, newest digit last
        ways[0] = 1;
        for (int cell = 0; cell < m * n; ++cell) {
            std::vector<long long> next(size);
            for (int p = 0; p < size; ++p) {
                if (ways[p] == 0) continue;
                int above = p % 3, left = p / (size / 3);
                for (int color = 0; color < 3; ++color) {
                    if ((cell % m > 0 && color == above) || (cell >= m && color == left)) continue;
                    int q = p % (size / 3) * 3 + color;
                    next[q] = (next[q] + ways[p]) % mod;
                }
            }
            ways = std::move(next);
        }
        long long total = 0;
        for (long long w : ways) total += w;
        return static_cast<int>(total % mod);
    }
};
