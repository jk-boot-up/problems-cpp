#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class MinCostConnectPoints {
public:
    int minCostConnectPoints(const std::vector<std::vector<int>>& points) {
        int n = std::ssize(points), total = 0;
        std::vector<std::vector<int>> pairs;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                pairs.push_back({std::abs(points[i][0] - points[j][0]) + std::abs(points[i][1] - points[j][1]), i, j});
        std::stable_sort(pairs.begin(), pairs.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<int> parent(n);
        for (int i = 0; i < n; ++i) parent[i] = i;
        for (const std::vector<int>& p : pairs) {
            int a = find(parent, p[1]), b = find(parent, p[2]);
            if (a == b) continue;
            parent[a] = b;
            total += p[0];
        }
        return total;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
