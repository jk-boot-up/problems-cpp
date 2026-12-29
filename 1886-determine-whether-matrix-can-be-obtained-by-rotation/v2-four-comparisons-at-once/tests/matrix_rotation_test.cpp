#include "../src/matrix_rotation.hpp"

#include "check.hpp"

static MatrixRotation solution;

TEST(examples) {
    expectTrue(solution.findRotation({{0, 1}, {1, 0}}, {{1, 0}, {0, 1}}));
    expectFalse(solution.findRotation({{0, 1}, {1, 1}}, {{1, 0}, {0, 1}}));
    expectTrue(solution.findRotation({{0, 0, 0}, {0, 1, 0}, {1, 1, 1}}, {{1, 1, 1}, {0, 1, 0}, {0, 0, 0}}));
}
