#include "../src/reverse_parentheses.hpp"

#include "check.hpp"

static ReverseParentheses solution;

TEST(examples) {
    expectEqual("dcba", solution.reverseParentheses("(abcd)"));
    expectEqual("iloveu", solution.reverseParentheses("(u(love)i)"));
    expectEqual("leetcode", solution.reverseParentheses("(ed(et(oc))el)"));
    expectEqual("abc", solution.reverseParentheses("abc"));
    expectEqual("abfedcg", solution.reverseParentheses("ab(cdef)g"));
}
