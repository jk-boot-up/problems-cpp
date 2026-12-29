#include "../src/possible_originals.hpp"

#include "check.hpp"

static PossibleOriginals solution;

TEST(examples) {
    expectEqual(5, solution.possibleStringCount("abbcccc"));
    expectEqual(1, solution.possibleStringCount("abcd"));
    expectEqual(4, solution.possibleStringCount("aaaa"));
}
