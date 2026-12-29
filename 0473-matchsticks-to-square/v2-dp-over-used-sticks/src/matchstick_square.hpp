#pragma once

#include <iterator>
#include <vector>

class MatchstickSquare {
public:
    bool makesquare(const std::vector<int>& matchsticks) {
        int n = std::ssize(matchsticks), total = 0;
        for (int m : matchsticks) total += m;
        if (total % 4 != 0) return false;
        int side = total / 4;
        std::vector<int> filled(1 << n, -1);
        filled[0] = 0;
        for (int mask = 0; mask < 1 << n; ++mask) {
            if (filled[mask] < 0) continue;
            for (int i = 0; i < n; ++i) {
                if (((mask >> i) & 1) == 1 || filled[mask] + matchsticks[i] > side) continue;
                filled[mask | (1 << i)] = (filled[mask] + matchsticks[i]) % side;
            }
        }
        return filled[(1 << n) - 1] == 0;
    }
};
