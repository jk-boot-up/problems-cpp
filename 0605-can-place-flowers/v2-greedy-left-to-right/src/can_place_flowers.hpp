#pragma once

#include <iterator>
#include <vector>

class CanPlaceFlowers {
public:
    bool canPlaceFlowers(const std::vector<int>& flowerbed, int n) {
        std::vector<int> bed = flowerbed;
        for (int i = 0; i < std::ssize(bed) && n > 0; ++i) {
            bool leftEmpty = i == 0 || bed[i - 1] == 0;
            bool rightEmpty = i == std::ssize(bed) - 1 || bed[i + 1] == 0;
            if (bed[i] == 0 && leftEmpty && rightEmpty) {
                bed[i] = 1;
                --n;
            }
        }
        return n <= 0;
    }
};
