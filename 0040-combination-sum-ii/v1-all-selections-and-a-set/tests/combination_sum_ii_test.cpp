#include "../src/combination_sum_ii.hpp"

#include "check.hpp"

static CombinationSumII solution;

TEST(example1) {
    expectEqual({{1, 1, 6}, {1, 2, 5}, {1, 7}, {2, 6}}, solution.combinationSum2({10, 1, 2, 7, 6, 1, 5}, 8));
}

TEST(example2) { expectEqual({{1, 2, 2}, {5}}, solution.combinationSum2({2, 5, 2, 1, 2}, 5)); }
