#pragma once

#include <algorithm>
#include <vector>

class MaximumCandies {
public:
    int maximumCandies(const std::vector<int>& candies, long long k) {
        int lo = 0, hi = 0;
        for (int c : candies) hi = std::max(hi, c);
        while (lo < hi) {
            int share = lo + (hi - lo + 1) / 2;
            long long children = 0;
            for (int c : candies) children += c / share;
            if (children >= k) lo = share;
            else hi = share - 1;
        }
        return lo;
    }
};
