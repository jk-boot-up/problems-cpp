#include "../src/distinct_subsequences.hpp"

#include "check.hpp"

static DistinctSubsequences solution;

TEST(examples) {
    expectEqual(7, solution.distinctSubseqII("abc"));
    expectEqual(6, solution.distinctSubseqII("aba"));
    expectEqual(3, solution.distinctSubseqII("aaa"));
}
