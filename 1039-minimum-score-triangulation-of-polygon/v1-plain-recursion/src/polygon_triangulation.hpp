#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class PolygonTriangulation {
public:
    int minScoreTriangulation(const std::vector<int>& values) {
        return cost(values, 0, static_cast<int>(values.size()) - 1);
    }

private:
    int cost(const std::vector<int>& v, int i, int j) {
        if (j - i < 2) return 0;
        int best = INT_MAX;
        for (int k = i + 1; k < j; ++k) best = std::min(best, cost(v, i, k) + cost(v, k, j) + v[i] * v[k] * v[j]);
        return best;
    }
};
