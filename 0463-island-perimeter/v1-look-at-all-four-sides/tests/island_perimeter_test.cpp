#include "../src/island_perimeter.hpp"

#include "check.hpp"

static IslandPerimeter solution;

TEST(examples) {
    expectEqual(16, solution.islandPerimeter({{0, 1, 0, 0}, {1, 1, 1, 0}, {0, 1, 0, 0}, {1, 1, 0, 0}}));
    expectEqual(4, solution.islandPerimeter({{1}}));
    expectEqual(4, solution.islandPerimeter({{1, 0}}));
    expectEqual(8, solution.islandPerimeter({{1, 1}, {1, 1}}));
}
