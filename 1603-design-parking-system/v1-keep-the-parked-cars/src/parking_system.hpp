#pragma once

#include <vector>

class ParkingSystem {
    std::vector<int> capacity;
    std::vector<int> parked;

public:
    ParkingSystem(int big, int medium, int small) { capacity = {0, big, medium, small}; }

    bool addCar(int carType) {
        int same = 0;
        for (int car : parked)
            if (car == carType) ++same;
        if (same == capacity[carType]) return false;
        parked.push_back(carType);
        return true;
    }
};
