#pragma once

#include <algorithm>
#include <vector>

class MagneticForce {
public:
    int maxDistance(std::vector<int> position, int m) {
        std::sort(position.begin(), position.end());
        for (int d = (position.back() - position[0]) / (m - 1);; --d) {
            int placed = 1, last = position[0];
            for (int p : position) {
                if (p - last >= d) {
                    ++placed;
                    last = p;
                }
            }
            if (placed >= m) return d;
        }
    }
};
