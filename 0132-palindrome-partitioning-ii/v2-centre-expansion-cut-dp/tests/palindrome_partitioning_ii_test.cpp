#include "../src/palindrome_partitioning_ii.hpp"

#include <string>

#include "check.hpp"

static PalindromePartitioningII solution;

static void cuts(const std::string& s, int expected) { expectEqual(expected, solution.minCut(s)); }

TEST(cutsTable) {
    cuts("aab", 1);
    cuts("a", 0);
    cuts("ab", 1);
    cuts("abccba", 0);
    cuts("abacdc", 1);
}
