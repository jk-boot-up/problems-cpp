#include "../src/adjacent_same_color.hpp"

#include "check.hpp"

static AdjacentSameColor solution;

TEST(examples) {
    expectEqual({0, 1, 1, 0, 2}, solution.colorTheArray(4, {{0, 2}, {1, 2}, {3, 1}, {1, 1}, {2, 1}}));
    expectEqual({0}, solution.colorTheArray(1, {{0, 100000}}));
    expectEqual({0, 1, 1}, solution.colorTheArray(2, {{0, 3}, {1, 3}, {1, 3}}));
}
