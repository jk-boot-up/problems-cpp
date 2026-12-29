#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class RearrangingFruits {
public:
    long long minCost(const std::vector<int>& basket1, const std::vector<int>& basket2) {
        std::vector<int> a = basket1;
        std::vector<int> b = basket2;
        std::sort(a.begin(), a.end());
        std::sort(b.begin(), b.end());
        std::vector<int> fromA;
        std::vector<int> fromB;
        int n = std::ssize(a), i = 0, j = 0;
        while (i < n || j < n) {
            if (i < n && j < n && a[i] == b[j]) {
                ++i;
                ++j;
            } else if (j == n || (i < n && a[i] < b[j])) {
                if (i + 1 == n || a[i + 1] != a[i]) return -1;
                fromA.push_back(a[i]);
                i += 2;
            } else {
                if (j + 1 == n || b[j + 1] != b[j]) return -1;
                fromB.push_back(b[j]);
                j += 2;
            }
        }
        long long cost = 0;
        int cheapest = std::min(a[0], b[0]), m = std::ssize(fromA);
        for (int k = 0; k < m; ++k) cost += std::min(2 * cheapest, std::min(fromA[k], fromB[m - 1 - k]));
        return cost;
    }
};
