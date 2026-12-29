#pragma once

#include <vector>

class KidsWithCandies {
public:
    std::vector<bool> kidsWithCandies(const std::vector<int>& candies, int extraCandies) {
        std::vector<bool> out;
        for (int own : candies) {
            bool greatest = true;
            for (int other : candies)
                if (other > own + extraCandies) greatest = false;
            out.push_back(greatest);
        }
        return out;
    }
};
