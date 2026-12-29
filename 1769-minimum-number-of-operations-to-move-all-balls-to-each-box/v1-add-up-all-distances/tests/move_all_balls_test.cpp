#include "../src/move_all_balls.hpp"

#include "check.hpp"

static MoveAllBalls solution;

TEST(examples) {
    expectEqual({1, 1, 3}, solution.minOperations("110"));
    expectEqual({11, 8, 5, 4, 3, 4}, solution.minOperations("001011"));
    expectEqual({0}, solution.minOperations("1"));
}
