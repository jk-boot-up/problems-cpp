#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class TwoCityScheduling {
public:
    int twoCitySchedCost(const std::vector<std::vector<int>>& costs) {
        int half = std::ssize(costs) / 2, far = INT_MAX / 2;
        std::vector<int> best(half + 1, far);
        best[0] = 0;
        for (int i = 0; i < std::ssize(costs); ++i) {
            for (int a = std::min(half, i + 1); a >= 0; --a) {
                int toB = i - a < half ? best[a] + costs[i][1] : far;
                int toA = a > 0 ? best[a - 1] + costs[i][0] : far;
                best[a] = std::min(far, std::min(toA, toB));
            }
        }
        return best[half];
    }
};
