#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <string>
#include <vector>

class StoneGameThree {
public:
    std::string stoneGameIII(const std::vector<int>& stoneValue) {
        int lead = this->lead(stoneValue, 0);
        return lead > 0 ? "Alice" : lead < 0 ? std::string("Bob") : "Tie";
    }

private:
    int lead(const std::vector<int>& v, int i) {
        if (i == std::ssize(v)) return 0;
        int best = INT_MIN, taken = 0;
        for (int j = i; j < std::min(i + 3, static_cast<int>(v.size())); ++j) {
            taken += v[j];
            best = std::max(best, taken - lead(v, j + 1));
        }
        return best;
    }
};
