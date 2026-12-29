#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class FrogJump {
public:
    bool canCross(const std::vector<int>& stones) { return cross(stones, 0, 0); }

private:
    bool cross(const std::vector<int>& stones, int i, int k) {
        if (i == std::ssize(stones) - 1) return true;
        for (int next = std::max(1, k - 1); next <= k + 1; ++next) {
            auto at = std::lower_bound(stones.begin() + i + 1, stones.end(), stones[i] + next);
            if (at == stones.end() || *at != stones[i] + next) continue;  // no stone at that distance
            if (cross(stones, static_cast<int>(at - stones.begin()), next)) return true;
        }
        return false;
    }
};
