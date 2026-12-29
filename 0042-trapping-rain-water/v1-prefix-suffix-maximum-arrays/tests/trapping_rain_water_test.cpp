#include "../src/trapping_rain_water.hpp"

#include "check.hpp"

static TrappingRainWater solution;

TEST(example1) { expectEqual(6, solution.trap({0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1})); }

TEST(example2) { expectEqual(9, solution.trap({4, 2, 0, 3, 2, 5})); }

TEST(noWalls) { expectEqual(0, solution.trap({1, 2, 3})); }
