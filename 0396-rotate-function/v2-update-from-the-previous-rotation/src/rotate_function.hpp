#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class RotateFunction {
public:
    int maxRotateFunction(const std::vector<int>& nums) {
        int n = std::ssize(nums), sum = 0, f = 0;
        for (int i = 0; i < n; ++i) {
            sum += nums[i];
            f += i * nums[i];
        }
        int best = f;
        for (int k = 1; k < n; ++k) {
            f += sum - n * nums[n - k];
            best = std::max(best, f);
        }
        return best;
    }
};
