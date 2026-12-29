#pragma once

#include <algorithm>
#include <vector>

class MinSidewayJumps {
public:
    int minSideJumps(const std::vector<int>& obstacles) {
        int blocked = 1'000'000;
        std::vector<int> cost = {1, 0, 1};
        for (int o : obstacles) {
            if (o > 0) cost[o - 1] = blocked;
            int jump = std::min(cost[0], std::min(cost[1], cost[2])) + 1;
            for (int lane = 0; lane < 3; ++lane)
                if (lane != o - 1) cost[lane] = std::min(cost[lane], jump);
        }
        return std::min(cost[0], std::min(cost[1], cost[2]));
    }
};
