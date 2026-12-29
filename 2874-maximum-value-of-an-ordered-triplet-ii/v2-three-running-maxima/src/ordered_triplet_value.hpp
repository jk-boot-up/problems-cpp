#pragma once

#include <algorithm>
#include <vector>

class OrderedTripletValue {
public:
    long long maximumTripletValue(const std::vector<int>& nums) {
        long long best = 0;
        int max = 0, difference = 0;
        for (int x : nums) {
            best = std::max(best, static_cast<long long>(difference) * x);
            difference = std::max(difference, max - x);
            max = std::max(max, x);
        }
        return best;
    }
};
