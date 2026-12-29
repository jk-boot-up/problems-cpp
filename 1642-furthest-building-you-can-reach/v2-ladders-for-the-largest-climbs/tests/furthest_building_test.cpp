#include "../src/furthest_building.hpp"

#include "check.hpp"

static FurthestBuilding solution;

TEST(examples) {
    expectEqual(4, solution.furthestBuilding({4, 2, 7, 6, 9, 14, 12}, 5, 1));
    expectEqual(7, solution.furthestBuilding({4, 12, 2, 7, 3, 18, 20, 3, 19}, 10, 2));
    expectEqual(3, solution.furthestBuilding({14, 3, 19, 3}, 17, 0));
    expectEqual(0, solution.furthestBuilding({5}, 0, 0));
}
