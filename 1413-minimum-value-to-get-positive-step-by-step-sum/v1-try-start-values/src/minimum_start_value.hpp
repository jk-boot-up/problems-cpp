#pragma once

#include <vector>

class MinimumStartValue {
public:
    int minStartValue(const std::vector<int>& nums) {
        for (int start = 1;; ++start) {
            int sum = start;
            bool ok = true;
            for (int x : nums) {
                sum += x;
                ok &= sum >= 1;
            }
            if (ok) return start;
        }
    }
};
