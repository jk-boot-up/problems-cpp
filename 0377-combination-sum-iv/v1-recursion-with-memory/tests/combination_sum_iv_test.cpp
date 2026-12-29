#include "../src/combination_sum_iv.hpp"

#include "check.hpp"

static CombinationSumIV solution;

TEST(examples) {
    expectEqual(7, solution.combinationSum4({1, 2, 3}, 4));
    expectEqual(0, solution.combinationSum4({9}, 3));
    expectEqual(1, solution.combinationSum4({1}, 1));
    expectEqual(181997601, solution.combinationSum4({1, 2, 3}, 32));
    expectEqual(1132436852, solution.combinationSum4({2, 1, 3}, 35));
}
