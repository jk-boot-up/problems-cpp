#include "../src/equal_digit_sum.hpp"

#include "check.hpp"

static EqualDigitSum solution;

TEST(examples) {
    expectEqual(54, solution.maximumSum({18, 43, 36, 13, 7}));
    expectEqual(-1, solution.maximumSum({10, 12, 19, 14}));
    expectEqual(1999999998, solution.maximumSum({999999999, 999999999}));
}
