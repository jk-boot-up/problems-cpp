#pragma once

#include <cmath>
#include <numeric>
#include <vector>

class RepairCars {
public:
    long long repairCars(const std::vector<int>& ranks, int cars) {
        long long lo = 1, hi = static_cast<long long>(ranks[0]) * cars * cars;
        while (lo < hi) {
            long long time = std::midpoint(lo, hi), repaired = 0;
            for (int r : ranks) repaired += static_cast<long long>(std::sqrt(static_cast<double>(time / r)));
            if (repaired >= cars) hi = time;
            else lo = time + 1;
        }
        return lo;
    }
};
