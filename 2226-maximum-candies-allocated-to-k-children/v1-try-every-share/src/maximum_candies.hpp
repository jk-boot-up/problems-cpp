#pragma once

#include <algorithm>
#include <vector>

class MaximumCandies {
public:
    int maximumCandies(const std::vector<int>& candies, long long k) {
        int share = 0;
        for (int c : candies) share = std::max(share, c);
        for (; share > 0; --share) {
            long long children = 0;
            for (int c : candies) children += c / share;
            if (children >= k) break;
        }
        return share;
    }
};
