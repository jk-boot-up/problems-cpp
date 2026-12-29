#pragma once

#include <algorithm>
#include <vector>

class CityWithFewestNeighbors {
public:
    int findTheCity(int n, const std::vector<std::vector<int>>& edges, int distanceThreshold) {
        std::vector<std::vector<int>> d(n, std::vector<int>(n));
        for (int i = 0; i < n; ++i) {
            std::fill(d[i].begin(), d[i].end(), 1'000'000'000);
            d[i][i] = 0;
        }
        for (const std::vector<int>& e : edges) d[e[0]][e[1]] = d[e[1]][e[0]] = e[2];
        for (int k = 0; k < n; ++k)
            for (int i = 0; i < n; ++i)
                for (int j = 0; j < n; ++j) d[i][j] = std::min(d[i][j], d[i][k] + d[k][j]);
        int best = -1, fewest = n;
        for (int i = 0; i < n; ++i) {
            int near = 0;
            for (int j = 0; j < n; ++j)
                if (i != j && d[i][j] <= distanceThreshold) ++near;
            if (near <= fewest) {
                fewest = near;
                best = i;
            }
        }
        return best;
    }
};
