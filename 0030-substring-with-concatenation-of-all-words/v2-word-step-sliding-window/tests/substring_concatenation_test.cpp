#include "../src/substring_concatenation.hpp"

#include "check.hpp"

static SubstringConcatenation solution;

TEST(example1) { expectEqual({0, 9}, solution.findSubstring("barfoothefoobarman", {"foo", "bar"})); }

TEST(duplicateWordsNoMatch) {
    expectEqual({}, solution.findSubstring("wordgoodgoodgoodbestword", {"word", "good", "best", "word"}));
}

TEST(overlappingMatches) {
    expectEqual({6, 9, 12}, solution.findSubstring("barfoofoobarthefoobarman", {"bar", "foo", "the"}));
}

TEST(repeatedWord) {
    expectEqual({8}, solution.findSubstring("wordgoodgoodgoodbestword", {"word", "good", "best", "good"}));
}
