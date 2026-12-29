#pragma once

#include <algorithm>
#include <vector>

class KidsWithCandies {
public:
    std::vector<bool> kidsWithCandies(const std::vector<int>& candies, int extraCandies) {
        int max = 0;
        for (int c : candies) max = std::max(max, c);
        std::vector<bool> out;
        for (int c : candies) out.push_back(c + extraCandies >= max);
        return out;
    }
};
