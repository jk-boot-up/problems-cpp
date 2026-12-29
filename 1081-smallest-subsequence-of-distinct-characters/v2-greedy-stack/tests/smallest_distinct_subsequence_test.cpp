#include "../src/smallest_distinct_subsequence.hpp"

#include "check.hpp"

static SmallestDistinctSubsequence solution;

TEST(examples) {
    expectEqual("abc", solution.smallestSubsequence("bcabc"));
    expectEqual("acdb", solution.smallestSubsequence("cbacdcbc"));
    expectEqual("letcod", solution.smallestSubsequence("leetcode"));
    expectEqual("z", solution.smallestSubsequence("zzz"));
}
