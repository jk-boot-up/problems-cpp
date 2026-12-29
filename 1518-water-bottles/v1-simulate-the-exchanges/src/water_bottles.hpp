#pragma once

class WaterBottles {
public:
    int numWaterBottles(int numBottles, int numExchange) {
        int drunk = numBottles, empty = numBottles;
        while (empty >= numExchange) {
            int full = empty / numExchange;
            drunk += full;
            empty = empty % numExchange + full;
        }
        return drunk;
    }
};
