#include "../src/trapping_rain_water_ii.hpp"

#include "check.hpp"

static TrappingRainWaterII solution;

TEST(examples) {
    expectEqual(4, solution.trapRainWater({{1, 4, 3, 1, 3, 2}, {3, 2, 1, 3, 2, 4}, {2, 3, 3, 2, 3, 1}}));
    expectEqual(10, solution.trapRainWater(
                        {{3, 3, 3, 3, 3}, {3, 2, 2, 2, 3}, {3, 2, 1, 2, 3}, {3, 2, 2, 2, 3}, {3, 3, 3, 3, 3}}));
    expectEqual(0, solution.trapRainWater({{1, 2}, {3, 4}}));
    expectEqual(14, solution.trapRainWater(
                        {{12, 13, 1, 12}, {13, 4, 13, 12}, {13, 8, 10, 12}, {12, 13, 12, 12}, {13, 13, 13, 13}}));
}
