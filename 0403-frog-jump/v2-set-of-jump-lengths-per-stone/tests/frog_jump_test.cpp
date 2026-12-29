#include "../src/frog_jump.hpp"

#include "check.hpp"

static FrogJump solution;

TEST(examples) {
    expectTrue(solution.canCross({0, 1, 3, 5, 6, 8, 12, 17}));
    expectFalse(solution.canCross({0, 1, 2, 3, 4, 8, 9, 11}));
    expectFalse(solution.canCross({0, 2}));
    expectTrue(solution.canCross({0, 1}));
    expectFalse(solution.canCross({0, 1, 3, 6, 10, 13, 15, 18, 2000000000}));
}
