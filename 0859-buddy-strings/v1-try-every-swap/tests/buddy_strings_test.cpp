#include "../src/buddy_strings.hpp"

#include "check.hpp"

static BuddyStrings solution;

TEST(examples) {
    expectTrue(solution.buddyStrings("ab", "ba"));
    expectFalse(solution.buddyStrings("ab", "ab"));
    expectTrue(solution.buddyStrings("aa", "aa"));
    expectFalse(solution.buddyStrings("abc", "abd"));
    expectFalse(solution.buddyStrings("abcd", "badc"));
    expectFalse(solution.buddyStrings("a", "ab"));
}
