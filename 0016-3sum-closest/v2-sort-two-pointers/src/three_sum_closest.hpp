#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class ThreeSumClosest {
public:
    int threeSumClosest(const std::vector<int>& nums, int target) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int best = a[0] + a[1] + a[2];
        for (int i = 0; i < std::ssize(a) - 2; ++i) {
            int l = i + 1, r = std::ssize(a) - 1;
            while (l < r) {
                int sum = a[i] + a[l] + a[r];
                if (std::abs(sum - target) < std::abs(best - target)) best = sum;
                if (sum < target) ++l;
                else if (sum > target) --r;
                else return sum;
            }
        }
        return best;
    }
};
