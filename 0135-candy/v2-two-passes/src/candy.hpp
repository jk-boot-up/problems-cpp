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
        for (int i = 1; i < n; ++i) {
            if (ratings[i] > ratings[i - 1]) {
                candies[i] = candies[i - 1] + 1;
            }
        }
        for (int i = n - 2; i >= 0; --i) {
            if (ratings[i] > ratings[i + 1]) {
                candies[i] = std::max(candies[i], candies[i + 1] + 1);
            }
        }
        return std::accumulate(candies.begin(), candies.end(), 0);
    }
};
