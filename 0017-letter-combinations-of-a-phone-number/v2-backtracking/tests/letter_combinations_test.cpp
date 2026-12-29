#include "../src/letter_combinations.hpp"

#include "check.hpp"

static LetterCombinations solution;

TEST(twoDigits) {
    expectEqual({"ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"}, solution.letterCombinations("23"));
}

TEST(empty) { expectEqual({}, solution.letterCombinations("")); }

TEST(fourLetterKey) { expectEqual({"p", "q", "r", "s"}, solution.letterCombinations("7")); }
