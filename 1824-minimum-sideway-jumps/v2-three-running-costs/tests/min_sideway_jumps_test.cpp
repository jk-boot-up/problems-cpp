#include "../src/min_sideway_jumps.hpp"

#include "check.hpp"

static MinSidewayJumps solution;

TEST(examples) {
    expectEqual(2, solution.minSideJumps({0, 1, 2, 3, 0}));
    expectEqual(0, solution.minSideJumps({0, 1, 1, 3, 3, 0}));
    expectEqual(2, solution.minSideJumps({0, 2, 1, 0, 3, 0}));
    expectEqual(0, solution.minSideJumps({0, 0}));
}
