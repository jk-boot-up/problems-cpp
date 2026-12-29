#include "../src/number_of_closed_islands.hpp"

#include "check.hpp"

static NumberOfClosedIslands solution;

TEST(examples) {
    expectEqual(2, solution.closedIsland({{1, 1, 1, 1, 1, 1, 1, 0},
                                          {1, 0, 0, 0, 0, 1, 1, 0},
                                          {1, 0, 1, 0, 1, 1, 1, 0},
                                          {1, 0, 0, 0, 0, 1, 0, 1},
                                          {1, 1, 1, 1, 1, 1, 1, 0}}));
    expectEqual(1, solution.closedIsland({{0, 0, 1, 0, 0}, {0, 1, 0, 1, 0}, {0, 1, 1, 1, 0}}));
    expectEqual(2, solution.closedIsland({{1, 1, 1, 1, 1, 1, 1},
                                          {1, 0, 0, 0, 0, 0, 1},
                                          {1, 0, 1, 1, 1, 0, 1},
                                          {1, 0, 1, 0, 1, 0, 1},
                                          {1, 0, 1, 1, 1, 0, 1},
                                          {1, 0, 0, 0, 0, 0, 1},
                                          {1, 1, 1, 1, 1, 1, 1}}));
}
