#pragma once

#include <vector>

class OddSumSubarrays {
public:
    int numOfSubarrays(const std::vector<int>& arr) {
        long long total = 0;
        std::vector<int> seen = {1, 0};
        int parity = 0;
        for (int x : arr) {
            parity = (parity + x) % 2;
            total += seen[1 - parity];
            ++seen[parity];
        }
        return static_cast<int>(total % 1'000'000'007);
    }
};
