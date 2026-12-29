#include "../src/shortest_cycle.hpp"

#include "check.hpp"

static ShortestCycle solution;

TEST(examples) {
    expectEqual(3, solution.findShortestCycle(7, {{0, 1}, {1, 2}, {2, 0}, {3, 4}, {4, 5}, {5, 6}, {6, 3}}));
    expectEqual(-1, solution.findShortestCycle(4, {{0, 1}, {0, 2}}));
    expectEqual(4, solution.findShortestCycle(6, {{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 0}, {1, 4}}));
}
