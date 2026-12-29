#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class MaxPointsOnALine {
public:
    int maxPoints(const std::vector<std::vector<int>>& points) {
        int n = std::ssize(points), best = 1;
        for (int i = 0; i < n; ++i) {
            MyHashMap<long long, int> slopes;
            for (int j = i + 1; j < n; ++j) {
                int dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
                int g = gcd(std::abs(dx), std::abs(dy));
                dx /= g;
                dy /= g;
                if (dx < 0 || (dx == 0 && dy < 0)) {
                    dx = -dx;
                    dy = -dy;
                }
                long long key = (static_cast<long long>(dx) << 32) | (dy & 0xffffffffLL);
                best = std::max(best, 1 + ++slopes[key]);
            }
        }
        return best;
    }

private:
    static int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }
};
