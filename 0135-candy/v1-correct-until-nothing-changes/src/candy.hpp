#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class Candy {
public:
    int candy(const std::vector<int>& ratings) {
        int n = std::ssize(ratings);
        std::vector<int> candies(n, 1);
        bool changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < n; ++i) {
                int need = 1;
                if (i > 0 && ratings[i] > ratings[i - 1]) need = candies[i - 1] + 1;
                if (i + 1 < n && ratings[i] > ratings[i + 1]) need = std::max(need, candies[i + 1] + 1);
                if (candies[i] < need) {
                    candies[i] = need;
                    changed = true;
                }
            }
        }
        return std::accumulate(candies.begin(), candies.end(), 0);
    }
};
