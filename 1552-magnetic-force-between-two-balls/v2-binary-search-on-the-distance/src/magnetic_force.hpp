#pragma once

#include <algorithm>
#include <vector>

class MagneticForce {
public:
    int maxDistance(std::vector<int> position, int m) {
        std::sort(position.begin(), position.end());
        int lo = 1, hi = (position.back() - position[0]) / (m - 1);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (fits(position, m, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

private:
    bool fits(const std::vector<int>& position, int m, int distance) {
        int placed = 1, last = position[0];
        for (int p : position) {
            if (p - last < distance) continue;
            ++placed;
            last = p;
        }
        return placed >= m;
    }
};
