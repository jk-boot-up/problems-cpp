#pragma once

#include <vector>

class UniqueBSTs {
public:
    int numTrees(int n) {
        std::vector<int> g(n + 1);
        g[0] = 1;
        for (int k = 1; k <= n; ++k) {
            for (int root = 1; root <= k; ++root) g[k] += g[root - 1] * g[k - root];
        }
        return g[n];
    }
};
