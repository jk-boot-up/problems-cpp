#include "../src/is_subsequence.hpp"

#include "check.hpp"

static IsSubsequence solution;

TEST(found) { expectTrue(solution.isSubsequence("abc", "ahbgdc")); }

TEST(notFound) { expectFalse(solution.isSubsequence("axc", "ahbgdc")); }

TEST(emptyIsAlwaysSubsequence) { expectTrue(solution.isSubsequence("", "abc")); }
