#pragma once

#include <algorithm>
#include <vector>

class MatchstickSquare {
public:
    bool makesquare(const std::vector<int>& matchsticks) {
        int total = 0;
        for (int m : matchsticks) total += m;
        if (total % 4 != 0) return false;
        std::vector<int> sorted = matchsticks;
        std::sort(sorted.begin(), sorted.end());
        std::vector<int> sides(4);
        return place(sorted, static_cast<int>(sorted.size()) - 1, sides, total / 4);
    }

private:
    bool place(const std::vector<int>& sticks, int i, std::vector<int>& sides, int length) {
        if (i < 0) return true;  // the total fits, so all sides are full
        for (int s = 0; s < 4; ++s) {
            bool sameAsBefore = false;
            for (int p = 0; p < s; ++p) sameAsBefore |= sides[p] == sides[s];
            if (sameAsBefore || sides[s] + sticks[i] > length) continue;
            sides[s] += sticks[i];
            if (place(sticks, i - 1, sides, length)) return true;
            sides[s] -= sticks[i];
        }
        return false;
    }
};
