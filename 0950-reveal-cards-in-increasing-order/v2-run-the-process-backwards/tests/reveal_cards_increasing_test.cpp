#include "../src/reveal_cards_increasing.hpp"

#include "check.hpp"

static RevealCardsIncreasing solution;

TEST(examples) {
    expectEqual({2, 13, 3, 11, 5, 17, 7}, solution.deckRevealedIncreasing({17, 13, 11, 2, 3, 5, 7}));
    expectEqual({1, 1000}, solution.deckRevealedIncreasing({1000, 1}));
    expectEqual({4}, solution.deckRevealedIncreasing({4}));
}
