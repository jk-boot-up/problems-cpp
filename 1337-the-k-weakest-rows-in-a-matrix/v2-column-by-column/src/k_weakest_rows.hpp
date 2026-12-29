#pragma once

#include <iterator>
#include <vector>

class KWeakestRows {
public:
    std::vector<int> kWeakestRows(const std::vector<std::vector<int>>& mat, int k) {
        std::vector<int> out(k);
        int found = 0, n = std::ssize(mat[0]);
        for (int c = 0; c <= n; ++c) {
            for (int r = 0; r < std::ssize(mat) && found < k; ++r) {
                bool endsHere = (c == n || mat[r][c] == 0) && (c == 0 || mat[r][c - 1] == 1);
                if (endsHere) out[found++] = r;
            }
        }
        return out;
    }
};
