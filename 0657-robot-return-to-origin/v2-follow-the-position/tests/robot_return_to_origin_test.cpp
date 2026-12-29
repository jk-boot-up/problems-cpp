#include "../src/robot_return_to_origin.hpp"

#include "check.hpp"

static RobotReturnToOrigin solution;

TEST(examples) {
    expectTrue(solution.judgeCircle("UD"));
    expectFalse(solution.judgeCircle("LL"));
    expectTrue(solution.judgeCircle("URDL"));
    expectFalse(solution.judgeCircle("UDL"));
}
