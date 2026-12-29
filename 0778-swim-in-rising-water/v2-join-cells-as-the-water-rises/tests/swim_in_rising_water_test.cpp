#include "../src/swim_in_rising_water.hpp"

#include "check.hpp"

static SwimInRisingWater solution;

TEST(examples) {
    expectEqual(3, solution.swimInWater({{0, 2}, {1, 3}}));
    expectEqual(
        16, solution.swimInWater(
                {{0, 1, 2, 3, 4}, {24, 23, 22, 21, 5}, {12, 13, 14, 15, 16}, {11, 17, 18, 19, 20}, {10, 9, 8, 7, 6}}));
}
