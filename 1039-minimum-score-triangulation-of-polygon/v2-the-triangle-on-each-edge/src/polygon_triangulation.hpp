#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class PolygonTriangulation {
public:
    int minScoreTriangulation(const std::vector<int>& values) {
        int n = std::ssize(values);
        std::vector<std::vector<int>> cost(n, std::vector<int>(n));
        for (int i = n - 3; i >= 0; --i) {
            for (int j = i + 2; j < n; ++j) {
                cost[i][j] = INT_MAX;
                for (int k = i + 1; k < j; ++k)
                    cost[i][j] = std::min(cost[i][j], cost[i][k] + cost[k][j] + values[i] * values[k] * values[j]);
            }
        }
        return cost[0][n - 1];
    }
};
