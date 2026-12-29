#pragma once

#include <algorithm>
#include <cstdlib>
#include <vector>

class TallestBillboard {
public:
    int tallestBillboard(const std::vector<int>& rods) {
        int total = 0;
        for (int r : rods) total += r;
        std::vector<int> low(total + 1, -1);
        low[0] = 0;
        for (int rod : rods) {
            std::vector<int> before = low;
            for (int d = 0; d + rod <= total; ++d) {
                if (before[d] < 0) continue;
                low[d + rod] = std::max(low[d + rod], before[d]);
                int e = std::abs(d - rod);
                low[e] = std::max(low[e], before[d] + std::min(d, rod));
            }
        }
        return low[0];
    }
};
