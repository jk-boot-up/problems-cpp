#include "../src/reverse_words_iii.hpp"

#include "check.hpp"

static ReverseWordsIII solution;

TEST(examples) {
    expectEqual("s'teL ekat edoCteeL tsetnoc", solution.reverseWords("Let's take LeetCode contest"));
    expectEqual("rM gniD", solution.reverseWords("Mr Ding"));
}
