#include "../src/maximum_width_ramp.hpp"

#include "check.hpp"

static MaximumWidthRamp solution;

TEST(examples) {
    expectEqual(4, solution.maxWidthRamp({6, 0, 8, 2, 1, 5}));
    expectEqual(7, solution.maxWidthRamp({9, 8, 1, 0, 1, 9, 4, 0, 4, 1}));
    expectEqual(0, solution.maxWidthRamp({3, 2, 1}));
    expectEqual(1, solution.maxWidthRamp({2, 2}));
}
