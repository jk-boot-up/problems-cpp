#include "../src/rotate_function.hpp"

#include "check.hpp"

static RotateFunction solution;

TEST(examples) {
    expectEqual(26, solution.maxRotateFunction({4, 3, 2, 6}));
    expectEqual(0, solution.maxRotateFunction({100}));
    expectEqual(-1, solution.maxRotateFunction({-1, -2}));
    expectEqual(330, solution.maxRotateFunction({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}));
}
