#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <string>
#include <vector>

class StoneGameThree {
public:
    std::string stoneGameIII(const std::vector<int>& stoneValue) {
        std::vector<int> lead(4);  // lead[j % 4] for the next three positions
        for (int i = std::ssize(stoneValue) - 1; i >= 0; --i) {
            int best = INT_MIN, taken = 0;
            for (int j = i; j < std::min(i + 3, static_cast<int>(stoneValue.size())); ++j) {
                taken += stoneValue[j];
                int rest = j + 1 == std::ssize(stoneValue) ? 0 : lead[(j + 1) % 4];
                best = std::max(best, taken - rest);
            }
            lead[i % 4] = best;
        }
        return lead[0] > 0 ? "Alice" : lead[0] < 0 ? std::string("Bob") : "Tie";
    }
};
