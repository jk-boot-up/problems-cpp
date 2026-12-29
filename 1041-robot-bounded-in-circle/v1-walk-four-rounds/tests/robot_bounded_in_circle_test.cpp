#include "../src/robot_bounded_in_circle.hpp"

#include "check.hpp"

static RobotBoundedInCircle solution;

TEST(examples) {
    expectTrue(solution.isRobotBounded("GGLLGG"));
    expectFalse(solution.isRobotBounded("GG"));
    expectTrue(solution.isRobotBounded("GL"));
    expectFalse(solution.isRobotBounded("GLRG"));
    expectFalse(solution.isRobotBounded("GLGLGGLGL"));
}
