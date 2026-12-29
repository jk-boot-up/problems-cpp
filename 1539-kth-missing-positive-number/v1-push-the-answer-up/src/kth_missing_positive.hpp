#pragma once

#include <vector>

class KthMissingPositive {
public:
    int findKthPositive(const std::vector<int>& arr, int k) {
        for (int x : arr) {
            if (x > k) break;
            ++k;
        }
        return k;
    }
};
