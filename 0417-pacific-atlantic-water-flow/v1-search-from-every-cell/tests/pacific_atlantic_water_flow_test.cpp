#include "../src/pacific_atlantic_water_flow.hpp"

#include <vector>

#include "check.hpp"

static PacificAtlanticWaterFlow solution;

TEST(example) {
    std::vector<std::vector<int>> h = {
        {1, 2, 2, 3, 5}, {3, 2, 3, 4, 4}, {2, 4, 5, 3, 1}, {6, 7, 1, 4, 5}, {5, 1, 1, 2, 4}};
    expectEqual({{0, 4}, {1, 3}, {1, 4}, {2, 2}, {3, 0}, {3, 1}, {4, 0}}, solution.pacificAtlantic(h));
}

TEST(single) { expectEqual({{0, 0}}, solution.pacificAtlantic({{1}})); }
