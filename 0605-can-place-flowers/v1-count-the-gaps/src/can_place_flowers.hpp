#pragma once

#include <vector>

class CanPlaceFlowers {
public:
    bool canPlaceFlowers(const std::vector<int>& flowerbed, int n) {
        int empty = 1, room = 0;
        for (int place : flowerbed) {
            if (place == 0) {
                ++empty;
            } else {
                room += (empty - 1) / 2;
                empty = 0;
            }
        }
        room += empty / 2;
        return room >= n;
    }
};
