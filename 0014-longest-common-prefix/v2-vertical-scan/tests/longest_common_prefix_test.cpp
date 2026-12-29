#include "../src/longest_common_prefix.hpp"

#include "check.hpp"

static LongestCommonPrefix solution;

TEST(sharedPrefix) { expectEqual("fl", solution.longestCommonPrefix({"flower", "flow", "flight"})); }

TEST(noPrefix) { expectEqual("", solution.longestCommonPrefix({"dog", "racecar", "car"})); }

TEST(singleString) { expectEqual("alone", solution.longestCommonPrefix({"alone"})); }

TEST(oneIsPrefixOfOther) { expectEqual("ab", solution.longestCommonPrefix({"abc", "ab"})); }
