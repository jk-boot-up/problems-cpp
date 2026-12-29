#include "../src/image_overlap.hpp"

#include "check.hpp"

static ImageOverlap solution;

TEST(examples) {
    expectEqual(3, solution.largestOverlap({{1, 1, 0}, {0, 1, 0}, {0, 1, 0}}, {{0, 0, 0}, {0, 1, 1}, {0, 0, 1}}));
    expectEqual(1, solution.largestOverlap({{1}}, {{1}}));
    expectEqual(0, solution.largestOverlap({{0}}, {{0}}));
    expectEqual(2, solution.largestOverlap({{1, 0, 0}, {0, 0, 0}, {0, 1, 0}}, {{0, 1, 0}, {0, 0, 0}, {0, 0, 1}}));
}
