#include "../src/three_digit_even.hpp"

#include "check.hpp"

static ThreeDigitEven solution;

TEST(examples) {
    expectEqual({102, 120, 130, 132, 210, 230, 302, 310, 312, 320}, solution.findEvenNumbers({2, 1, 3, 0}));
    expectEqual({222, 228, 282, 288, 822, 828, 882}, solution.findEvenNumbers({2, 2, 8, 8, 2}));
    expectEqual({}, solution.findEvenNumbers({3, 7, 5}));
}
