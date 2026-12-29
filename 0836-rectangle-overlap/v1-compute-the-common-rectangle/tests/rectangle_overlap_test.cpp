#include "../src/rectangle_overlap.hpp"

#include "check.hpp"

static RectangleOverlap solution;

TEST(examples) {
    expectTrue(solution.isRectangleOverlap({0, 0, 2, 2}, {1, 1, 3, 3}));
    expectFalse(solution.isRectangleOverlap({0, 0, 1, 1}, {1, 0, 2, 1}));
    expectFalse(solution.isRectangleOverlap({0, 0, 1, 1}, {2, 2, 3, 3}));
    expectTrue(solution.isRectangleOverlap({-1000000000, -1000000000, 1000000000, 1000000000}, {0, 0, 1, 1}));
    expectFalse(solution.isRectangleOverlap({0, 0, 5, 1}, {1, 2, 3, 4}));
}
