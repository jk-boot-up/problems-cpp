#include "../src/third_maximum.hpp"

#include <climits>

#include "check.hpp"

static ThirdMaximum solution;

TEST(examples) {
    expectEqual(1, solution.thirdMax({3, 2, 1}));
    expectEqual(2, solution.thirdMax({1, 2}));
    expectEqual(1, solution.thirdMax({2, 2, 3, 1}));
    expectEqual(INT_MIN, solution.thirdMax({1, 2, INT_MIN}));
}
