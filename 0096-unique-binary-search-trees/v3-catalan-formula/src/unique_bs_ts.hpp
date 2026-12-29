#pragma once

class UniqueBSTs {
public:
    int numTrees(int n) {
        long long catalan = 1;
        for (int k = 0; k < n; ++k) catalan = catalan * 2 * (2 * k + 1) / (k + 2);
        return static_cast<int>(catalan);
    }
};
