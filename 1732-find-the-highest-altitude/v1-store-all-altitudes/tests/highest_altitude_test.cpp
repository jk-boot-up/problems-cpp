#include "../src/highest_altitude.hpp"

#include "check.hpp"

static HighestAltitude solution;

TEST(examples) {
    expectEqual(1, solution.largestAltitude({-5, 1, 5, 0, -7}));
    expectEqual(0, solution.largestAltitude({-4, -3, -2, -1, 4, 3, 2}));
}
