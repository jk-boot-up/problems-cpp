#include "../src/count_vowel_substrings.hpp"

#include "check.hpp"

static CountVowelSubstrings solution;

TEST(examples) {
    expectEqual(2, solution.countVowelSubstrings("aeiouu"));
    expectEqual(0, solution.countVowelSubstrings("unicornarihan"));
    expectEqual(7, solution.countVowelSubstrings("cuaieuouac"));
    expectEqual(0, solution.countVowelSubstrings("aeio"));
}
