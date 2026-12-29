#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class HighestAltitude {
public:
    int largestAltitude(const std::vector<int>& gain) {
        std::vector<int> altitude(gain.size() + 1);
        for (int i = 0; i < std::ssize(gain); ++i) altitude[i + 1] = altitude[i] + gain[i];
        return *std::max_element(altitude.begin(), altitude.end());
    }
};
