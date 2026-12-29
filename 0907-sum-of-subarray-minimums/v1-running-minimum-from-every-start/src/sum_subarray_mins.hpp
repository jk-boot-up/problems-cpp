#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SumSubarrayMins {
public:
    int sumSubarrayMins(const std::vector<int>& arr) {
        long long sum = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            int min = arr[i];
            for (int j = i; j < std::ssize(arr); ++j) {
                min = std::min(min, arr[j]);
                sum += min;
            }
        }
        return static_cast<int>(sum % 1'000'000'007);
    }
};
