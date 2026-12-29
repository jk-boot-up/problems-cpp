#include "../src/ways_to_form_target.hpp"

#include "check.hpp"

static WaysToFormTarget solution;

TEST(examples) {
    expectEqual(6, solution.numWays({"acca", "bbbb", "caca"}, "aba"));
    expectEqual(4, solution.numWays({"abba", "baab"}, "bab"));
    expectEqual(1, solution.numWays({"abcd"}, "abcd"));
    expectEqual(0, solution.numWays({"ab"}, "abc"));
}
