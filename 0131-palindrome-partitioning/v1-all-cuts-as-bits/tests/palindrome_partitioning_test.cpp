#include "../src/palindrome_partitioning.hpp"

#include "check.hpp"

static PalindromePartitioning solution;

TEST(aab) { expectEqual({{"a", "a", "b"}, {"aa", "b"}}, solution.partition("aab")); }

TEST(single) { expectEqual({{"a"}}, solution.partition("a")); }
