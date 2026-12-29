#include "../src/interleaving_string.hpp"

#include "check.hpp"

static InterleavingString solution;

TEST(examples) {
    expectTrue(solution.isInterleave("aabcc", "dbbca", "aadbbcbcac"));
    expectFalse(solution.isInterleave("aabcc", "dbbca", "aadbbbaccc"));
    expectTrue(solution.isInterleave("", "", ""));
}

TEST(lengthMismatch) { expectFalse(solution.isInterleave("a", "b", "a")); }
