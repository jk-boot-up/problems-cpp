#include "../src/robot_collisions.hpp"

#include "check.hpp"

static RobotCollisions solution;

TEST(examples) {
    expectEqual({2, 17, 9, 15, 10}, solution.survivedRobotsHealths({5, 4, 3, 2, 1}, {2, 17, 9, 15, 10}, "RRRRR"));
    expectEqual({14}, solution.survivedRobotsHealths({3, 5, 2, 6}, {10, 10, 15, 12}, "RLRL"));
    expectEqual({}, solution.survivedRobotsHealths({1, 2, 5, 6}, {10, 10, 11, 11}, "RLRL"));
    expectEqual({3}, solution.survivedRobotsHealths({1, 2, 3}, {1, 2, 5}, "RRL"));
}
