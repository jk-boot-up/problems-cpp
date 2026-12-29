#include "../src/water_bottles.hpp"

#include "check.hpp"

static WaterBottles solution;

TEST(examples) {
    expectEqual(13, solution.numWaterBottles(9, 3));
    expectEqual(19, solution.numWaterBottles(15, 4));
    expectEqual(1, solution.numWaterBottles(1, 2));
    expectEqual(3, solution.numWaterBottles(2, 2));
}
