#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LargestRearrangedSubmatrix {
public:
    int largestSubmatrix(const std::vector<std::vector<int>>& matrix) {
        int n = std::ssize(matrix[0]), best = 0;
        std::vector<int> height(n);
        for (const std::vector<int>& row : matrix) {
            for (int c = 0; c < n; ++c) height[c] = row[c] == 0 ? 0 : height[c] + 1;
            std::vector<int> sorted = height;
            std::sort(sorted.begin(), sorted.end());
            for (int i = 0; i < n; ++i) best = std::max(best, sorted[i] * (n - i));
        }
        return best;
    }
};
