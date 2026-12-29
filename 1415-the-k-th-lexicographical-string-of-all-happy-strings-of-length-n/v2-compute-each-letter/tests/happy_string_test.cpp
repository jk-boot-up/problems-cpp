#include "../src/happy_string.hpp"

#include "check.hpp"

static HappyString solution;

TEST(examples) {
    expectEqual("c", solution.getHappyString(1, 3));
    expectEqual("", solution.getHappyString(1, 4));
    expectEqual("cab", solution.getHappyString(3, 9));
    expectEqual("abab", solution.getHappyString(4, 1));
}
