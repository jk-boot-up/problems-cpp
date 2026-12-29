#pragma once

#include <bit>
#include <utility>
#include <vector>

class Combinations {
public:
    std::vector<std::vector<int>> combine(int n, int k) {
        std::vector<std::vector<int>> out;
        for (int mask = (1 << n) - 1; mask >= 0; --mask) {
            if (std::popcount(static_cast<unsigned>(mask)) != k) continue;
            std::vector<int> chosen;
            for (int x = 1; x <= n; ++x)
                if (((mask >> (n - x)) & 1) == 1) chosen.push_back(x);
            out.push_back(std::move(chosen));
        }
        return out;
    }
};
