#pragma once

#include <algorithm>
#include <vector>

class HiddenSequences {
public:
    int numberOfArrays(const std::vector<int>& differences, int lower, int upper) {
        long long value = 0, min = 0, max = 0;
        for (int d : differences) {
            value += d;
            min = std::min(min, value);
            max = std::max(max, value);
        }
        return static_cast<int>(std::max<long long>(0, (upper - lower) - (max - min) + 1));
    }
};
