#include "../src/remove_duplicate_letters.hpp"

#include "check.hpp"

static RemoveDuplicateLetters solution;

TEST(examples) {
    expectEqual("abc", solution.removeDuplicateLetters("bcabc"));
    expectEqual("acdb", solution.removeDuplicateLetters("cbacdcbc"));
    expectEqual("a", solution.removeDuplicateLetters("aaa"));
    expectEqual("bac", solution.removeDuplicateLetters("bbcaac"));
}
