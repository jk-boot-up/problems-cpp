#include "../src/maximize_distance.hpp"

#include "check.hpp"

static MaximizeDistance solution;

TEST(examples) {
    expectEqual(2, solution.maxDistToClosest({1, 0, 0, 0, 1, 0, 1}));
    expectEqual(3, solution.maxDistToClosest({1, 0, 0, 0}));
    expectEqual(1, solution.maxDistToClosest({0, 1}));
    expectEqual(3, solution.maxDistToClosest({0, 0, 0, 1, 0, 0, 1}));
}
