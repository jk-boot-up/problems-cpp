#include "../src/string_game_character.hpp"

#include "check.hpp"

static StringGameCharacter solution;

TEST(examples) {
    expectEqual('b', solution.kthCharacter(5));
    expectEqual('c', solution.kthCharacter(10));
    expectEqual('a', solution.kthCharacter(1));
    expectEqual('i', solution.kthCharacter(256));
}
