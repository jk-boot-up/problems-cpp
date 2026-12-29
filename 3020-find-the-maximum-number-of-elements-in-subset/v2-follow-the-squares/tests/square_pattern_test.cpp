#include "../src/square_pattern.hpp"

#include "check.hpp"

static SquarePattern solution;

TEST(examples) {
    expectEqual(3, solution.maximumLength({5, 4, 1, 2, 2}));
    expectEqual(1, solution.maximumLength({1, 3, 2, 4}));
    expectEqual(5, solution.maximumLength({1, 1, 1, 1, 1, 1}));
    expectEqual(5, solution.maximumLength({2, 2, 4, 4, 16, 16}));
    expectEqual(1, solution.maximumLength({1000000000, 1000000000}));
}
