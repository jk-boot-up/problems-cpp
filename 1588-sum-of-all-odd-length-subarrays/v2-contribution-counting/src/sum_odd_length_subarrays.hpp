#pragma once

#include <iterator>
#include <vector>

class SumOddLengthSubarrays {
public:
    int sumOddLengthSubarrays(const std::vector<int>& arr) {
        int n = std::ssize(arr), sum = 0;
        for (int i = 0; i < n; ++i) sum += arr[i] * (((i + 1) * (n - i) + 1) / 2);
        return sum;
    }
};
