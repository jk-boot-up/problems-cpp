#include "../src/words_from_characters.hpp"

#include "check.hpp"

static WordsFromCharacters solution;

TEST(examples) {
    expectEqual(6, solution.countCharacters({"cat", "bt", "hat", "tree"}, "atach"));
    expectEqual(10, solution.countCharacters({"hello", "world", "leetcode"}, "welldonehoneyr"));
    expectEqual(0, solution.countCharacters({"aa"}, "a"));
}
