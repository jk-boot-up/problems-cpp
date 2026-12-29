#include "../src/redundant_connection.hpp"

#include "check.hpp"

static RedundantConnection solution;

TEST(examples) {
    expectEqual({2, 3}, solution.findRedundantConnection({{1, 2}, {1, 3}, {2, 3}}));
    expectEqual({1, 4}, solution.findRedundantConnection({{1, 2}, {2, 3}, {3, 4}, {1, 4}, {1, 5}}));
}
