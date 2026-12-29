#include "../src/k_diff_pairs.hpp"

#include "check.hpp"

static KDiffPairs solution;

TEST(examples) {
    expectEqual(2, solution.findPairs({3, 1, 4, 1, 5}, 2));
    expectEqual(4, solution.findPairs({1, 2, 3, 4, 5}, 1));
    expectEqual(1, solution.findPairs({1, 3, 1, 5, 4}, 0));
    expectEqual(2, solution.findPairs({-1, -3, 1, 1}, 2));
}
