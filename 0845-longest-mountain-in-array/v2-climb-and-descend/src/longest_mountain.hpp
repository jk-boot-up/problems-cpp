#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestMountain {
public:
    int longestMountain(const std::vector<int>& arr) {
        int best = 0, foot = 0;
        while (foot + 1 < std::ssize(arr)) {
            int peak = foot;
            while (peak + 1 < std::ssize(arr) && arr[peak] < arr[peak + 1]) ++peak;
            int end = peak;
            while (end + 1 < std::ssize(arr) && arr[end] > arr[end + 1]) ++end;
            if (peak > foot && end > peak) best = std::max(best, end - foot + 1);
            foot = std::max(end, foot + 1);
        }
        return best;
    }
};
