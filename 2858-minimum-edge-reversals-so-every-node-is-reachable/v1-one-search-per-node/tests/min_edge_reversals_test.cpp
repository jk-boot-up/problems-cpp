#include "../src/min_edge_reversals.hpp"

#include "check.hpp"

static MinEdgeReversals solution;

TEST(examples) {
    expectEqual({1, 1, 0, 2}, solution.minEdgeReversals(4, {{2, 0}, {2, 1}, {1, 3}}));
    expectEqual({2, 0, 1}, solution.minEdgeReversals(3, {{1, 2}, {2, 0}}));
    expectEqual({0, 1}, solution.minEdgeReversals(2, {{0, 1}}));
}
