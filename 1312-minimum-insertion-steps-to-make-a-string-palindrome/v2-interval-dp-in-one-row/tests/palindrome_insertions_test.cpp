#include "../src/palindrome_insertions.hpp"

#include "check.hpp"

static PalindromeInsertions solution;

TEST(examples) {
    expectEqual(0, solution.minInsertions("zzazz"));
    expectEqual(2, solution.minInsertions("mbadm"));
    expectEqual(5, solution.minInsertions("leetcode"));
    expectEqual(0, solution.minInsertions("a"));
}
