#include "../src/furthest_point.hpp"

#include "check.hpp"

static FurthestPoint solution;

TEST(examples) {
    expectEqual(3, solution.furthestDistanceFromOrigin("L_RL__R"));
    expectEqual(5, solution.furthestDistanceFromOrigin("_R__LL_"));
    expectEqual(7, solution.furthestDistanceFromOrigin("_______"));
}
