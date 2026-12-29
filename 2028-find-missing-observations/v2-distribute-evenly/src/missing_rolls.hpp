#pragma once

#include <iterator>
#include <vector>

class MissingRolls {
public:
    std::vector<int> missingRolls(const std::vector<int>& rolls, int mean, int n) {
        int missing = mean * (n + std::ssize(rolls));
        for (int r : rolls) missing -= r;
        if (missing < n || missing > 6 * n) return {};
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i) out[i] = missing / n + (i < missing % n ? 1 : 0);
        return out;
    }
};
