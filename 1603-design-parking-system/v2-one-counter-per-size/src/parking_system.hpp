#pragma once

#include <vector>

class ParkingSystem {
    std::vector<int> free;

public:
    ParkingSystem(int big, int medium, int small) { free = {0, big, medium, small}; }

    bool addCar(int carType) {
        if (free[carType] == 0) return false;
        --free[carType];
        return true;
    }
};
