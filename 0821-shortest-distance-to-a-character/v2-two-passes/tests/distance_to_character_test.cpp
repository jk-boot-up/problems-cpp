#include "../src/distance_to_character.hpp"

#include "check.hpp"

static DistanceToCharacter solution;

TEST(examples) {
    expectEqual({3, 2, 1, 0, 1, 0, 0, 1, 2, 2, 1, 0}, solution.shortestToChar("loveleetcode", 'e'));
    expectEqual({3, 2, 1, 0}, solution.shortestToChar("aaab", 'b'));
    expectEqual({0, 1, 2}, solution.shortestToChar("bca", 'b'));
}
