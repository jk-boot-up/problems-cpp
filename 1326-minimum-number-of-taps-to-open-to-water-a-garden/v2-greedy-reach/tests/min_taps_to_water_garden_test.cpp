#include "../src/min_taps_to_water_garden.hpp"

#include "check.hpp"

static MinTapsToWaterGarden solution;

TEST(examples) {
    expectEqual(1, solution.minTaps(5, {3, 4, 1, 1, 0, 0}));
    expectEqual(-1, solution.minTaps(3, {0, 0, 0, 0}));
    expectEqual(3, solution.minTaps(7, {1, 2, 1, 0, 2, 1, 0, 1}));
    expectEqual(2, solution.minTaps(8, {4, 0, 0, 0, 0, 0, 0, 0, 4}));
}
