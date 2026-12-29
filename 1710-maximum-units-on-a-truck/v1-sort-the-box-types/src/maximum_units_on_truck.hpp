#pragma once

#include <algorithm>
#include <vector>

class MaximumUnitsOnTruck {
public:
    int maximumUnits(std::vector<std::vector<int>> boxTypes, int truckSize) {
        std::stable_sort(boxTypes.begin(), boxTypes.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return b[1] < a[1]; });
        int units = 0;
        for (const std::vector<int>& type : boxTypes) {
            int boxes = std::min(type[0], truckSize);
            units += boxes * type[1];
            truckSize -= boxes;
        }
        return units;
    }
};
