#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class MoveChips {
public:
    int minCostToMoveChips(const std::vector<int>& position) {
        int best = std::ssize(position);
        for (int target : position) {
            int cost = 0;
            for (int p : position) cost += std::abs(p - target) % 2;
            best = std::min(best, cost);
        }
        return best;
    }
};
