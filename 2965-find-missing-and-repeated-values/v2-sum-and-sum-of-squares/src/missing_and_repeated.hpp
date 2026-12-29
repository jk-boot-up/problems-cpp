#pragma once

#include <vector>

class MissingAndRepeated {
public:
    std::vector<int> findMissingAndRepeatedValues(const std::vector<std::vector<int>>& grid) {
        long long d = 0, q = 0, expected = 1;
        for (const std::vector<int>& row : grid) {
            for (int x : row) {
                d += x - expected;
                q += static_cast<long long>(x) * x - expected * expected;
                ++expected;
            }
        }
        long long sum = q / d;
        return {static_cast<int>(sum + d) / 2, static_cast<int>(sum - d) / 2};
    }
};
