#include "../src/scramble_string.hpp"

#include <string>

#include "check.hpp"

static void checks(const std::string& a, const std::string& b, bool expected) {
    expectEqual(expected, ScrambleString().isScramble(a, b));
}

TEST(checksTable) {
    checks("great", "rgeat", true);
    checks("abcde", "caebd", false);
    checks("a", "a", true);
    checks("abcdbdacbdac", "bdacabcdbdac", true);
}
