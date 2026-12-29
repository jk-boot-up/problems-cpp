#include "../src/generated_string.hpp"

#include "check.hpp"

static GeneratedString solution;

TEST(examples) {
    expectEqual("ababa", solution.generateString("TFTF", "ab"));
    expectEqual("", solution.generateString("TFTF", "abc"));
    expectEqual("a", solution.generateString("F", "d"));
    expectEqual("bb", solution.generateString("FF", "a"));
    expectEqual("baaba", solution.generateString("FTFF", "aa"));
}
