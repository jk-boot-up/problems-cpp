#include "../src/rotate_string.hpp"

#include "check.hpp"

static RotateString solution;

TEST(examples) {
    expectTrue(solution.rotateString("abcde", "cdeab"));
    expectFalse(solution.rotateString("abcde", "abced"));
    expectFalse(solution.rotateString("aa", "a"));
    expectTrue(solution.rotateString("aab", "aba"));
    expectTrue(solution.rotateString("x", "x"));
}
