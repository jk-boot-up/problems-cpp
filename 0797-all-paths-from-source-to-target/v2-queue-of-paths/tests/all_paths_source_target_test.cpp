#include "../src/all_paths_source_target.hpp"

#include <iterator>

#include "check.hpp"

static AllPathsSourceTarget solution;

TEST(examples) {
    expectEqual({{0, 1, 3}, {0, 2, 3}}, solution.allPathsSourceTarget({{1, 2}, {3}, {3}, {}}));
    expectEqual(5, std::ssize(solution.allPathsSourceTarget({{4, 3, 1}, {3, 2, 4}, {3}, {4}, {}})));
}
