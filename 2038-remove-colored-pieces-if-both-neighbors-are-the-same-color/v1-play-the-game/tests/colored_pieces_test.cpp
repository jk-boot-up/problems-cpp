#include "../src/colored_pieces.hpp"

#include "check.hpp"

static ColoredPieces solution;

TEST(examples) {
    expectTrue(solution.winnerOfGame("AAABABB"));
    expectFalse(solution.winnerOfGame("AA"));
    expectFalse(solution.winnerOfGame("ABBBBBBBAAA"));
    expectFalse(solution.winnerOfGame("AAABBB"));
    expectTrue(solution.winnerOfGame("AAAAABBB"));
}
