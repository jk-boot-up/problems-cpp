#include "../src/trie.hpp"

#include "check.hpp"

TEST(example) {
    Trie t;
    t.insert("apple");
    expectTrue(t.search("apple"));
    expectFalse(t.search("app"));
    expectTrue(t.startsWith("app"));
    t.insert("app");
    expectTrue(t.search("app"));
    expectFalse(t.startsWith("b"));
}
