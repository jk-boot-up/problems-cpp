#include "../src/most_common_word.hpp"

#include "check.hpp"

static MostCommonWord solution;

TEST(examples) {
    expectEqual("ball", solution.mostCommonWord("Bob hit a ball, the hit BALL flew far after it was hit.", {"hit"}));
    expectEqual("a", solution.mostCommonWord("a.", {}));
    expectEqual("b", solution.mostCommonWord("a, a, a, a, b,b,b,c, c", {"a"}));
}
