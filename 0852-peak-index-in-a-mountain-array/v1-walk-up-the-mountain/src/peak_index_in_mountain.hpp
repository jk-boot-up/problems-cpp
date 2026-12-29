#pragma once

#include <vector>

class PeakIndexInMountain {
public:
    int peakIndexInMountainArray(const std::vector<int>& arr) {
        int i = 0;
        while (arr[i] < arr[i + 1]) ++i;
        return i;
    }
};
