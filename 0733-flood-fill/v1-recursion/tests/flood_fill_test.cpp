#include "../src/flood_fill.hpp"

#include "check.hpp"

static FloodFill solution;

TEST(examples) {
    expectEqual({{2, 2, 2}, {2, 2, 0}, {2, 0, 1}}, solution.floodFill({{1, 1, 1}, {1, 1, 0}, {1, 0, 1}}, 1, 1, 2));
    expectEqual({{0, 0, 0}, {0, 0, 0}}, solution.floodFill({{0, 0, 0}, {0, 0, 0}}, 0, 0, 0));
}
