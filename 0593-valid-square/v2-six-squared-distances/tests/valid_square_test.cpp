#include "../src/valid_square.hpp"

#include "check.hpp"

static ValidSquare solution;

TEST(examples) {
    expectTrue(solution.validSquare({0, 0}, {1, 1}, {1, 0}, {0, 1}));
    expectFalse(solution.validSquare({0, 0}, {1, 1}, {1, 0}, {0, 12}));
    expectTrue(solution.validSquare({1, 0}, {-1, 0}, {0, 1}, {0, -1}));
    expectFalse(solution.validSquare({0, 0}, {0, 0}, {0, 0}, {0, 0}));
    expectFalse(solution.validSquare({0, 0}, {2, 1}, {4, 0}, {2, -1}));
}
