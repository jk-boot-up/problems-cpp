#include "../src/remove_occurrences.hpp"

#include "check.hpp"

static RemoveOccurrences solution;

TEST(examples) {
    expectEqual("dab", solution.removeOccurrences("daabcbaabcbc", "abc"));
    expectEqual("ab", solution.removeOccurrences("axxxxyyyyb", "xy"));
    expectEqual("", solution.removeOccurrences("aaaa", "a"));
    expectEqual("ab", solution.removeOccurrences("ab", "abc"));
}
