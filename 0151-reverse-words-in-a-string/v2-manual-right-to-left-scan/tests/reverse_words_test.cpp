#include "../src/reverse_words.hpp"

#include "check.hpp"

static ReverseWords solution;

TEST(simple) { expectEqual("blue is sky the", solution.reverseWords("the sky is blue")); }

TEST(trimsOuterSpaces) { expectEqual("world hello", solution.reverseWords("  hello world  ")); }

TEST(collapsesInnerSpaces) { expectEqual("example good a", solution.reverseWords("a good   example")); }
