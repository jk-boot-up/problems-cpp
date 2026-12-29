#pragma once

#include <iterator>
#include <vector>

class SumOddLengthSubarrays {
public:
    int sumOddLengthSubarrays(const std::vector<int>& arr) {
        int n = std::ssize(arr), sum = 0;
        std::vector<int> prefix(n + 1);
        for (int i = 0; i < n; ++i) prefix[i + 1] = prefix[i] + arr[i];
        for (int i = 0; i < n; ++i)
            for (int len = 1; i + len <= n; len += 2) sum += prefix[i + len] - prefix[i];
        return sum;
    }
};
