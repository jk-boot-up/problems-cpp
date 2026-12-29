#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MissingRolls {
public:
    std::vector<int> missingRolls(const std::vector<int>& rolls, int mean, int n) {
        int missing = mean * (n + std::ssize(rolls));
        for (int r : rolls) missing -= r;
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i) {
            out[i] = std::min(6, missing - (n - 1 - i));
            if (out[i] < 1) return {};
            missing -= out[i];
        }
        return missing == 0 ? out : std::vector<int>{};
    }
};
