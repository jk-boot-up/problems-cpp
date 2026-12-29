#include "../src/word_ladder.hpp"

#include "check.hpp"

static WordLadder solution;

TEST(reachable) { expectEqual(5, solution.ladderLength("hit", "cog", {"hot", "dot", "dog", "lot", "log", "cog"})); }

TEST(endMissing) { expectEqual(0, solution.ladderLength("hit", "cog", {"hot", "dot", "dog", "lot", "log"})); }

TEST(oneStep) { expectEqual(2, solution.ladderLength("a", "c", {"a", "b", "c"})); }
