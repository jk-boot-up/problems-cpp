#include "../src/reverse_string_two.hpp"

#include "check.hpp"

static ReverseStringTwo solution;

TEST(examples) {
    expectEqual("bacdfeg", solution.reverseStr("abcdefg", 2));
    expectEqual("bacd", solution.reverseStr("abcd", 2));
    expectEqual("cba", solution.reverseStr("abc", 5));
    expectEqual("abc", solution.reverseStr("abc", 1));
}
