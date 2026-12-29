#pragma once

#include <algorithm>
#include <vector>

class MoveChips {
public:
    int minCostToMoveChips(const std::vector<int>& position) {
        int odd = 0;
        for (int p : position) odd += p % 2;
        return std::min(odd, static_cast<int>(position.size()) - odd);
    }
};
