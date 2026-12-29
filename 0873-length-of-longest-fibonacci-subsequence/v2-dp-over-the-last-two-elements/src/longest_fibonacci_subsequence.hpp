#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestFibonacciSubsequence {
public:
    int lenLongestFibSubseq(const std::vector<int>& arr) {
        int n = std::ssize(arr), best = 0;
        std::vector<std::vector<int>> length(n, std::vector<int>(n));
        for (int k = 2; k < n; ++k) {
            for (int i = 0, j = k - 1; i < j;) {
                int sum = arr[i] + arr[j];
                if (sum < arr[k]) ++i;
                else if (sum > arr[k]) --j;
                else {
                    length[j][k] = std::max(2, length[i][j]) + 1;
                    best = std::max(best, length[j][k]);
                    ++i;
                    --j;
                }
            }
        }
        return best;
    }
};
