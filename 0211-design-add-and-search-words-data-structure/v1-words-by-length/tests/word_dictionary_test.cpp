#include "../src/word_dictionary.hpp"

#include "check.hpp"

TEST(example) {
    WordDictionary d;
    d.addWord("bad");
    d.addWord("dad");
    d.addWord("mad");
    expectFalse(d.search("pad"));
    expectTrue(d.search("bad"));
    expectTrue(d.search(".ad"));
    expectTrue(d.search("b.."));
    expectFalse(d.search("b."));
    expectFalse(d.search("...."));
}
