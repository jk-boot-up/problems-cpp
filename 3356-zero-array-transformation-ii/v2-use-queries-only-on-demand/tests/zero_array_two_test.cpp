#include "../src/zero_array_two.hpp"

#include "check.hpp"

static ZeroArrayTwo solution;

TEST(examples) {
    expectEqual(2, solution.minZeroArray({2, 0, 2}, {{0, 2, 1}, {0, 2, 1}, {1, 1, 3}}));
    expectEqual(-1, solution.minZeroArray({4, 3, 2, 1}, {{1, 3, 2}, {0, 2, 1}}));
    expectEqual(0, solution.minZeroArray({0, 0}, {{0, 1, 1}}));
    expectEqual(3, solution.minZeroArray({0, 8}, {{0, 1, 4}, {0, 0, 5}, {1, 1, 4}}));
}
