#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class FruitsIntoBaskets {
public:
    int numOfUnplacedFruits(const std::vector<int>& fruits, const std::vector<int>& baskets) {
        int size = 1;
        while (size < std::ssize(baskets)) size *= 2;
        std::vector<int> max(2 * size);
        std::copy_n(baskets.begin(), std::ssize(baskets), max.begin() + size);
        for (int i = size - 1; i > 0; --i) max[i] = std::max(max[2 * i], max[2 * i + 1]);
        int unplaced = 0;
        for (int fruit : fruits) {
            if (max[1] < fruit) {
                ++unplaced;
                continue;
            }
            int node = 1;
            while (node < size) node = max[2 * node] >= fruit ? 2 * node : 2 * node + 1;
            max[node] = 0;
            while ((node /= 2) > 0) max[node] = std::max(max[2 * node], max[2 * node + 1]);
        }
        return unplaced;
    }
};
