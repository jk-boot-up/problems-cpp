#pragma once

#include <algorithm>
#include <vector>

class MaximumUnitsOnTruck {
public:
    int maximumUnits(const std::vector<std::vector<int>>& boxTypes, int truckSize) {
        std::vector<int> boxesWithUnits(1001);
        for (const std::vector<int>& b : boxTypes) boxesWithUnits[b[1]] += b[0];
        int units = 0;
        for (int u = 1000; u >= 1 && truckSize > 0; --u) {
            int take = std::min(truckSize, boxesWithUnits[u]);
            units += take * u;
            truckSize -= take;
        }
        return units;
    }
};
