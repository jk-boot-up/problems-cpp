#include "../src/sort_vowels.hpp"

#include "check.hpp"

static SortVowels solution;

TEST(examples) {
    expectEqual("lEOtcede", solution.sortVowels("lEetcOde"));
    expectEqual("lYmpH", solution.sortVowels("lYmpH"));
    expectEqual("Aaeu", solution.sortVowels("uaeA"));
}
