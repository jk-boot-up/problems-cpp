#pragma once

#include <iterator>
#include <vector>

class FruitsIntoBaskets {
public:
    int numOfUnplacedFruits(const std::vector<int>& fruits, const std::vector<int>& baskets) {
        std::vector<bool> used(baskets.size());
        int unplaced = 0;
        for (int fruit : fruits) {
            int b = 0;
            while (b < std::ssize(baskets) && (used[b] || baskets[b] < fruit)) ++b;
            if (b == std::ssize(baskets)) ++unplaced;
            else used[b] = true;
        }
        return unplaced;
    }
};
