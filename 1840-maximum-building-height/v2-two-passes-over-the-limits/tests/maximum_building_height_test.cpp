#include "../src/maximum_building_height.hpp"

#include "check.hpp"

static MaximumBuildingHeight solution;

TEST(examples) {
    expectEqual(2, solution.maxBuilding(5, {{2, 1}, {4, 1}}));
    expectEqual(5, solution.maxBuilding(6, {}));
    expectEqual(5, solution.maxBuilding(10, {{5, 3}, {2, 5}, {7, 4}, {10, 3}}));
    expectEqual(999999999, solution.maxBuilding(1000000000, {}));
}
