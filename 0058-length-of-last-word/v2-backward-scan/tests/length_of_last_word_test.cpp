#include "../src/length_of_last_word.hpp"

#include "check.hpp"

static LengthOfLastWord solution;

TEST(simple) { expectEqual(5, solution.lengthOfLastWord("Hello World")); }

TEST(trailingSpaces) { expectEqual(4, solution.lengthOfLastWord("   fly me   to   the moon  ")); }

TEST(singleWord) { expectEqual(5, solution.lengthOfLastWord("luffy")); }
