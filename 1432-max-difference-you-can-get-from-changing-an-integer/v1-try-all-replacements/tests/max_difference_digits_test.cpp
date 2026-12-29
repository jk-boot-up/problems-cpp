#include "../src/max_difference_digits.hpp"

#include "check.hpp"

static MaxDifferenceDigits solution;

TEST(examples) {
    expectEqual(888, solution.maxDiff(555));
    expectEqual(8, solution.maxDiff(9));
    expectEqual(820000, solution.maxDiff(123456));
    expectEqual(80000, solution.maxDiff(10000));
    expectEqual(8700, solution.maxDiff(9288));
}
