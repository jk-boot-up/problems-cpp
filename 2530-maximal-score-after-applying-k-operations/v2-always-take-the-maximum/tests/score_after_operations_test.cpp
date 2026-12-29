#include "../src/score_after_operations.hpp"

#include "check.hpp"

static ScoreAfterOperations solution;

TEST(examples) {
    expectEqual(50LL, solution.maxKelements({10, 10, 10, 10, 10}, 5));
    expectEqual(17LL, solution.maxKelements({1, 10, 3, 3, 3}, 3));
    expectEqual(7LL, solution.maxKelements({4}, 3));
}
