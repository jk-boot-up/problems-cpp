#include "../src/water_and_jug.hpp"

#include "check.hpp"

static WaterAndJug solution;

TEST(examples) {
    expectTrue(solution.canMeasureWater(3, 5, 4));
    expectFalse(solution.canMeasureWater(2, 6, 5));
    expectTrue(solution.canMeasureWater(1, 2, 3));
    expectFalse(solution.canMeasureWater(1, 2, 4));
}
