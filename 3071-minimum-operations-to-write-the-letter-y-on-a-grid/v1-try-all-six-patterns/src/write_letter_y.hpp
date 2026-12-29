#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class WriteLetterY {
public:
    int minimumOperationsToWriteY(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), best = n * n;
        for (int a = 0; a < 3; ++a) {
            for (int b = 0; b < 3; ++b) {
                if (a == b) continue;
                int changes = 0;
                for (int r = 0; r < n; ++r) {
                    for (int c = 0; c < n; ++c) {
                        bool y = r > n / 2 ? c == n / 2 : c == r || c + r == n - 1;
                        if (grid[r][c] != (y ? a : b)) ++changes;
                    }
                }
                best = std::min(best, changes);
            }
        }
        return best;
    }
};
