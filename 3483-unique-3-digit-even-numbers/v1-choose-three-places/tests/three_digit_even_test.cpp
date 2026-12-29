#include "../src/three_digit_even.hpp"

#include "check.hpp"

static ThreeDigitEven solution;

TEST(examples) {
    expectEqual(12, solution.totalNumbers({1, 2, 3, 4}));
    expectEqual(2, solution.totalNumbers({0, 2, 2}));
    expectEqual(1, solution.totalNumbers({6, 6, 6}));
    expectEqual(0, solution.totalNumbers({1, 3, 5}));
}
