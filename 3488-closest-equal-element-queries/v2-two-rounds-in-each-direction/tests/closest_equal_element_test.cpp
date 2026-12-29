#include "../src/closest_equal_element.hpp"

#include "check.hpp"

static ClosestEqualElement solution;

TEST(examples) {
    expectEqual({2, -1, 3}, solution.solveQueries({1, 3, 1, 4, 1, 3, 2}, {0, 3, 5}));
    expectEqual({-1, -1, -1, -1}, solution.solveQueries({1, 2, 3, 4}, {0, 1, 2, 3}));
    expectEqual({1, 1}, solution.solveQueries({6, 6}, {0, 1}));
    expectEqual({1}, solution.solveQueries({5, 2, 3, 5}, {3}));
}
