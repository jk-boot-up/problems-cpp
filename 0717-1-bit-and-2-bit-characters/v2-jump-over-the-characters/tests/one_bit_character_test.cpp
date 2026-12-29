#include "../src/one_bit_character.hpp"

#include "check.hpp"

static OneBitCharacter solution;

TEST(examples) {
    expectTrue(solution.isOneBitCharacter({1, 0, 0}));
    expectFalse(solution.isOneBitCharacter({1, 1, 1, 0}));
    expectTrue(solution.isOneBitCharacter({0}));
    expectFalse(solution.isOneBitCharacter({0, 1, 0}));
}
