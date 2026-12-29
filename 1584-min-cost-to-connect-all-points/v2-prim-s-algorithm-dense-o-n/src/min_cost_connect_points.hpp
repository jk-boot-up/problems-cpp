#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <vector>

class MinCostConnectPoints {
public:
    int minCostConnectPoints(const std::vector<std::vector<int>>& points) {
        int n = std::ssize(points), total = 0;
        std::vector<int> best(n);
        std::vector<bool> inTree(n);
        std::fill(best.begin(), best.end(), INT_MAX);
        best[0] = 0;
        for (int round = 0; round < n; ++round) {
            int u = -1;
            for (int i = 0; i < n; ++i) {
                if (!inTree[i] && (u < 0 || best[i] < best[u])) u = i;
            }
            inTree[u] = true;
            total += best[u];
            for (int v = 0; v < n; ++v) {
                if (!inTree[v]) {
                    int d = std::abs(points[u][0] - points[v][0]) + std::abs(points[u][1] - points[v][1]);
                    if (d < best[v]) best[v] = d;
                }
            }
        }
        return total;
    }
};
