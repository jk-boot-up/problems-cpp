#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class MinCostToCutStick {
public:
    int minCost(int n, const std::vector<int>& cuts) { return cut(0, n, cuts); }

private:
    int cut(int from, int to, const std::vector<int>& cuts) {
        int best = INT_MAX;
        for (int c : cuts)
            if (from < c && c < to) best = std::min(best, cut(from, c, cuts) + cut(c, to, cuts));
        return best == INT_MAX ? 0 : best + to - from;
    }
};
