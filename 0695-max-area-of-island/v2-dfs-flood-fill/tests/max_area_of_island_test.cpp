#include "../src/max_area_of_island.hpp"

#include <vector>

#include "check.hpp"

static MaxAreaOfIsland solution;

TEST(examples) {
    std::vector<std::vector<int>> g = {{0, 0, 1, 0, 0}, {0, 1, 1, 0, 1}, {0, 0, 0, 1, 1}, {1, 1, 0, 1, 1}};
    expectEqual(5, solution.maxAreaOfIsland(g));
    expectEqual(0, solution.maxAreaOfIsland(lvalue(std::vector<std::vector<int>>{{0, 0, 0}})));
}
