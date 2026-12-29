#include "../src/reverse_only_letters.hpp"

#include "check.hpp"

static ReverseOnlyLetters solution;

TEST(examples) {
    expectEqual("dc-ba", solution.reverseOnlyLetters("ab-cd"));
    expectEqual("j-Ih-gfE-dCba", solution.reverseOnlyLetters("a-bC-dEf-ghIj"));
    expectEqual("Qedo1ct-eeLg=ntse-T!", solution.reverseOnlyLetters("Test1ng-Leet=code-Q!"));
    expectEqual("7_28]", solution.reverseOnlyLetters("7_28]"));
}
