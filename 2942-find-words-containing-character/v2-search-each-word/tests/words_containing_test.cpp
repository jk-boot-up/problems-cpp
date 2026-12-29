#include "../src/words_containing.hpp"

#include "check.hpp"

static WordsContaining solution;

TEST(examples) {
    expectEqual({0, 1}, solution.findWordsContaining({"leet", "code"}, 'e'));
    expectEqual({0, 2}, solution.findWordsContaining({"abc", "bcd", "aaaa", "cbc"}, 'a'));
    expectEqual({}, solution.findWordsContaining({"abc", "bcd", "aaaa", "cbc"}, 'z'));
}
