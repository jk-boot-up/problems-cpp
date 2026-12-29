#include "../src/combination_sum_iii.hpp"

#include "check.hpp"

static CombinationSumIII solution;

TEST(examples) {
    expectEqual({{1, 2, 4}}, solution.combinationSum3(3, 7));
    expectEqual({{1, 2, 6}, {1, 3, 5}, {2, 3, 4}}, solution.combinationSum3(3, 9));
    expectEqual({}, solution.combinationSum3(4, 1));
    expectEqual({{1, 2, 3, 4, 5, 6, 7, 8, 9}}, solution.combinationSum3(9, 45));
}
