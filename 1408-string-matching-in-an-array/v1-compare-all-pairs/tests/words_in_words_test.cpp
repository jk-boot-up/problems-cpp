#include "../src/words_in_words.hpp"

#include "check.hpp"

static WordsInWords solution;

TEST(examples) {
    expectEqual({"as", "hero"}, solution.stringMatching({"mass", "as", "hero", "superhero"}));
    expectEqual({"et", "code"}, solution.stringMatching({"leetcode", "et", "code"}));
    expectEqual({}, solution.stringMatching({"blue", "green", "bu"}));
}
