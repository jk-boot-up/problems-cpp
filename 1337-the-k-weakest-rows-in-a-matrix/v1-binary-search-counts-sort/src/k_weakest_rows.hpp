#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class KWeakestRows {
public:
    std::vector<int> kWeakestRows(const std::vector<std::vector<int>>& mat, int k) {
        int m = std::ssize(mat);
        std::vector<int> key(m);
        for (int i = 0; i < m; ++i) key[i] = soldiers(mat[i]) * m + i;
        std::sort(key.begin(), key.end());
        std::vector<int> out(k);
        for (int i = 0; i < k; ++i) out[i] = key[i] % m;
        return out;
    }

private:
    int soldiers(const std::vector<int>& row) {
        int lo = 0, hi = std::ssize(row);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (row[mid] == 1) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
