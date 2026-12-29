#include "../src/add_two_integers.hpp"

#include "check.hpp"

static AddTwoIntegers solution;

TEST(examples) {
    expectEqual(17, solution.sum(12, 5));
    expectEqual(-6, solution.sum(-10, 4));
    expectEqual(0, solution.sum(-7, 7));
    expectEqual(-200, solution.sum(-100, -100));
}
