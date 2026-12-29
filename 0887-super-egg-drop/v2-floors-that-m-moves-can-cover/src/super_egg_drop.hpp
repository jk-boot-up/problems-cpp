#pragma once

#include <vector>

class SuperEggDrop {
public:
    int superEggDrop(int k, int n) {
        std::vector<int> floors(k + 1);
        int moves = 0;
        for (; floors[k] < n; ++moves)
            for (int e = k; e > 0; --e) floors[e] += floors[e - 1] + 1;
        return moves;
    }
};
