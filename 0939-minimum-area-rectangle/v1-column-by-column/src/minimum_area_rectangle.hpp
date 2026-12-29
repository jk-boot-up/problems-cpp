#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class MinimumAreaRectangle {
public:
    int minAreaRect(const std::vector<std::vector<int>>& points) {
        std::vector<std::vector<int>> p = points;
        std::sort(p.begin(), p.end());   // by x, then by y
        MyHashMap<long long, int> last;  // pair of y values -> x of the last column that has both
        int best = INT_MAX;
        for (int j = 0; j < std::ssize(p); ++j) {
            for (int i = j - 1; i >= 0 && p[i][0] == p[j][0]; --i) {
                long long pair = p[i][1] * 100'000LL + p[j][1];
                if (std::optional<int> before = last.get(pair)) {
                    best = std::min(best, (p[j][0] - *before) * (p[j][1] - p[i][1]));
                }
                last[pair] = p[j][0];
            }
        }
        return best == INT_MAX ? 0 : best;
    }
};
