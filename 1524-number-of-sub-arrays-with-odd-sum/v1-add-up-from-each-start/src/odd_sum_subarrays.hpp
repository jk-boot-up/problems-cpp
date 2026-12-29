#pragma once

#include <iterator>
#include <vector>

class OddSumSubarrays {
public:
    int numOfSubarrays(const std::vector<int>& arr) {
        long long total = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            int parity = 0;
            for (int j = i; j < std::ssize(arr); ++j) {
                parity = (parity + arr[j]) % 2;
                total += parity;
            }
        }
        return static_cast<int>(total % 1'000'000'007);
    }
};
