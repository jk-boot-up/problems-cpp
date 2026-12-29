#include "../src/matching_subsequences.hpp"

#include "check.hpp"

static MatchingSubsequences solution;

TEST(examples) {
    expectEqual(3, solution.numMatchingSubseq("abcde", {"a", "bb", "acd", "ace"}));
    expectEqual(2, solution.numMatchingSubseq("dsahjpjauf", {"ahjpjau", "ja", "ahbwzgqnuk", "tnmlanowax"}));
    expectEqual(1, solution.numMatchingSubseq("aab", {"aa", "aaa"}));
}
