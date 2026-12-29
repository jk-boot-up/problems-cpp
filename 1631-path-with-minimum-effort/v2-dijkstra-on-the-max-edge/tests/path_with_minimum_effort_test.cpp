#include "../src/path_with_minimum_effort.hpp"

#include "check.hpp"

static PathWithMinimumEffort solution;

TEST(examples) {
    expectEqual(2, solution.minimumEffortPath({{1, 2, 2}, {3, 8, 2}, {5, 3, 5}}));
    expectEqual(1, solution.minimumEffortPath({{1, 2, 3}, {3, 8, 4}, {5, 3, 5}}));
    expectEqual(0, solution.minimumEffortPath(
                       {{1, 2, 1, 1, 1}, {1, 2, 1, 2, 1}, {1, 2, 1, 2, 1}, {1, 2, 1, 2, 1}, {1, 1, 1, 2, 1}}));
    expectEqual(0, solution.minimumEffortPath({{5}}));
}
