#pragma once

#include <algorithm>
#include <vector>

class MinimumStartValue {
public:
    int minStartValue(const std::vector<int>& nums) {
        int sum = 0, low = 0;
        for (int x : nums) {
            sum += x;
            low = std::min(low, sum);
        }
        return 1 - low;
    }
};
