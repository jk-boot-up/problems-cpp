#pragma once

class UniqueBSTs {
public:
    int numTrees(int n) {
        if (n <= 1) return 1;
        int count = 0;
        for (int root = 1; root <= n; ++root) count += numTrees(root - 1) * numTrees(n - root);
        return count;
    }
};
