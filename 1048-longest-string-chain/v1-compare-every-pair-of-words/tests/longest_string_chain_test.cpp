#include "../src/longest_string_chain.hpp"

#include "check.hpp"

static LongestStringChain solution;

TEST(examples) {
    expectEqual(4, solution.longestStrChain({"a", "b", "ba", "bca", "bda", "bdca"}));
    expectEqual(5, solution.longestStrChain({"xbc", "pcxbcf", "xb", "cxbc", "pcxbc"}));
    expectEqual(1, solution.longestStrChain({"abcd", "dbqca"}));
}
