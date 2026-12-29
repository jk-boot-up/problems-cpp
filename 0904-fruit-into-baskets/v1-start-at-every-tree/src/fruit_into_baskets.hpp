#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class FruitIntoBaskets {
public:
    int totalFruit(const std::vector<int>& fruits) {
        int best = 0;
        for (int i = 0; i < std::ssize(fruits); ++i) {
            int a = fruits[i], b = -1, j = i;
            for (; j < std::ssize(fruits); ++j) {
                if (fruits[j] == a || fruits[j] == b) continue;
                if (b != -1) break;
                b = fruits[j];
            }
            best = std::max(best, j - i);
        }
        return best;
    }
};
