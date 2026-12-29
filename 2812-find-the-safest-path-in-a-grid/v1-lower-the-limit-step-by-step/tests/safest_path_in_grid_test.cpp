#include "../src/safest_path_in_grid.hpp"

#include "check.hpp"

static SafestPathInGrid solution;

TEST(examples) {
    expectEqual(0, solution.maximumSafenessFactor({{1, 0, 0}, {0, 0, 0}, {0, 0, 1}}));
    expectEqual(2, solution.maximumSafenessFactor({{0, 0, 1}, {0, 0, 0}, {0, 0, 0}}));
    expectEqual(2, solution.maximumSafenessFactor({{0, 0, 0, 1}, {0, 0, 0, 0}, {0, 0, 0, 0}, {1, 0, 0, 0}}));
    expectEqual(0, solution.maximumSafenessFactor({{1}}));
}
