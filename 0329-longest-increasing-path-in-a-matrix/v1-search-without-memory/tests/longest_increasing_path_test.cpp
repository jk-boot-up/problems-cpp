#include "../src/longest_increasing_path.hpp"

#include "check.hpp"

static LongestIncreasingPath solution;

TEST(examples) {
    expectEqual(4, solution.longestIncreasingPath({{9, 9, 4}, {6, 6, 8}, {2, 1, 1}}));
    expectEqual(4, solution.longestIncreasingPath({{3, 4, 5}, {3, 2, 6}, {2, 2, 1}}));
    expectEqual(1, solution.longestIncreasingPath({{1}}));
}
