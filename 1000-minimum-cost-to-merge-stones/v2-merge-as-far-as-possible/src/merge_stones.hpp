#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MergeStones {
public:
    int mergeStones(const std::vector<int>& stones, int k) {
        int n = std::ssize(stones);
        if ((n - 1) % (k - 1) != 0) return -1;
        std::vector<int> prefix(n + 1);
        for (int i = 0; i < n; ++i) prefix[i + 1] = prefix[i] + stones[i];
        std::vector<std::vector<int>> cost(n, std::vector<int>(n));
        for (int width = k - 1; width < n; ++width) {
            for (int i = 0; i + width < n; ++i) {
                int j = i + width;
                cost[i][j] = INT_MAX;
                for (int mid = i; mid < j; mid += k - 1)
                    cost[i][j] = std::min(cost[i][j], cost[i][mid] + cost[mid + 1][j]);
                if (width % (k - 1) == 0) cost[i][j] += prefix[j + 1] - prefix[i];
            }
        }
        return cost[0][n - 1];
    }
};
