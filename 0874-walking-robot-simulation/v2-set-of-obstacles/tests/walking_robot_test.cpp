#include "../src/walking_robot.hpp"

#include "check.hpp"

static WalkingRobot solution;

TEST(examples) {
    expectEqual(25, solution.robotSim({4, -1, 3}, {}));
    expectEqual(65, solution.robotSim({4, -1, 4, -2, 4}, {{2, 4}}));
    expectEqual(36, solution.robotSim({6, -1, -1, 6}, {{0, 0}}));
}
