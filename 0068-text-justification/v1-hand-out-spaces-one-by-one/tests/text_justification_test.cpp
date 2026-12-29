#include "../src/text_justification.hpp"

#include <string>
#include <vector>

#include "check.hpp"

static TextJustification solution;

TEST(example1) {
    std::vector<std::string> words = {"This", "is", "an", "example", "of", "text", "justification."};
    expectEqual({"This    is    an", "example  of text", "justification.  "}, solution.fullJustify(words, 16));
}

TEST(lastLineLeftJustified) {
    std::vector<std::string> words = {"What", "must", "be", "acknowledgment", "shall", "be"};
    expectEqual({"What   must   be", "acknowledgment  ", "shall be        "}, solution.fullJustify(words, 16));
}

TEST(singleWord) { expectEqual({"hi   "}, solution.fullJustify({"hi"}, 5)); }
