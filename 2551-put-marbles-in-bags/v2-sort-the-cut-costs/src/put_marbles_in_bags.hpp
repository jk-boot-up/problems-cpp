#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class PutMarblesInBags {
public:
    long long putMarbles(const std::vector<int>& weights, int k) {
        int cuts = std::ssize(weights) - 1;
        std::vector<int> cost(cuts);
        for (int i = 0; i < cuts; ++i) cost[i] = weights[i] + weights[i + 1];
        std::sort(cost.begin(), cost.end());
        long long difference = 0;
        for (int i = 0; i < k - 1; ++i) difference += cost[cuts - 1 - i] - cost[i];
        return difference;
    }
};
