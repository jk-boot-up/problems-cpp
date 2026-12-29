#include "../src/flip_image.hpp"

#include "check.hpp"

static FlipImage solution;

TEST(examples) {
    expectEqual({{1, 0, 0}, {0, 1, 0}, {1, 1, 1}}, solution.flipAndInvertImage({{1, 1, 0}, {1, 0, 1}, {0, 0, 0}}));
    expectEqual({{1, 1, 0, 0}, {0, 1, 1, 0}, {0, 0, 0, 1}, {1, 0, 1, 0}},
                solution.flipAndInvertImage({{1, 1, 0, 0}, {1, 0, 0, 1}, {0, 1, 1, 1}, {1, 0, 1, 0}}));
}
