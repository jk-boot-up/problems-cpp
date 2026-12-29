#include "../src/robot_with_string.hpp"

#include "check.hpp"

static RobotWithString solution;

TEST(examples) {
    expectEqual("azz", solution.robotWithString("zza"));
    expectEqual("abc", solution.robotWithString("bac"));
    expectEqual("addb", solution.robotWithString("bdda"));
    expectEqual("a", solution.robotWithString("a"));
}
