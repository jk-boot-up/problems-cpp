#include "../src/valid_triangle_number.hpp"

#include "check.hpp"

static ValidTriangleNumber solution;

TEST(examples) {
    expectEqual(3, solution.triangleNumber({2, 2, 3, 4}));
    expectEqual(4, solution.triangleNumber({4, 2, 3, 4}));
    expectEqual(0, solution.triangleNumber({0, 0, 0}));
    expectEqual(0, solution.triangleNumber({1, 2, 3}));
}
