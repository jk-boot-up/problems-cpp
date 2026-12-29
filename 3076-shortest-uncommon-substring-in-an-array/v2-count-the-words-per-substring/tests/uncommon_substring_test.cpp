#include "../src/uncommon_substring.hpp"

#include "check.hpp"

static UncommonSubstring solution;

TEST(examples) {
    expectEqual({"ab", "", "ba", ""}, solution.shortestSubstrings({"cab", "ad", "bad", "c"}));
    expectEqual({"", "", "abcd"}, solution.shortestSubstrings({"abc", "bcd", "abcd"}));
    expectEqual({"aa", "b"}, solution.shortestSubstrings({"aa", "ab"}));
}
