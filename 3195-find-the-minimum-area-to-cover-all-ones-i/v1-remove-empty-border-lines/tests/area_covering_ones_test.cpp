#include "../src/area_covering_ones.hpp"

#include "check.hpp"

static AreaCoveringOnes solution;

TEST(examples) {
    expectEqual(6, solution.minimumArea({{0, 1, 0}, {1, 0, 1}}));
    expectEqual(1, solution.minimumArea({{1, 0}, {0, 0}}));
    expectEqual(4, solution.minimumArea({{0, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 0}}));
}
