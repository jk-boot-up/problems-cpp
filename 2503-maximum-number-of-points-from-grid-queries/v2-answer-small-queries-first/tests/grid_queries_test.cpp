#include "../src/grid_queries.hpp"

#include "check.hpp"

static GridQueries solution;

TEST(examples) {
    expectEqual({5, 8, 1}, solution.maxPoints({{1, 2, 3}, {2, 5, 7}, {3, 5, 1}}, {5, 6, 2}));
    expectEqual({0}, solution.maxPoints({{5, 2, 1}, {1, 1, 2}}, {3}));
    expectEqual({4, 4, 1}, solution.maxPoints({{1, 2}, {3, 4}}, {9, 5, 2}));
}
