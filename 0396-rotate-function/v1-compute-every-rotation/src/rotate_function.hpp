#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class RotateFunction {
public:
    int maxRotateFunction(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = INT_MIN;
        for (int k = 0; k < n; ++k) {
            int f = 0;
            for (int i = 0; i < n; ++i) f += i * nums[(i - k + n) % n];
            best = std::max(best, f);
        }
        return best;
    }
};
