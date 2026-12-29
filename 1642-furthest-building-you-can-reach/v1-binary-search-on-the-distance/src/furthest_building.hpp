#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class FurthestBuilding {
public:
    int furthestBuilding(const std::vector<int>& heights, int bricks, int ladders) {
        int lo = 0, hi = std::ssize(heights) - 1;
        while (lo < hi) {
            int mid = static_cast<int>(static_cast<unsigned>(lo + hi + 1) >> 1);
            if (reachable(heights, mid, bricks, ladders)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

private:
    bool reachable(const std::vector<int>& h, int target, int bricks, int ladders) {
        std::vector<int> climbs(target);
        for (int i = 0; i < target; ++i) climbs[i] = std::max(0, h[i + 1] - h[i]);
        std::sort(climbs.begin(), climbs.end());
        long long need = 0;
        for (int i = 0; i < target - ladders; ++i) need += climbs[i];
        return need <= bricks;
    }
};
