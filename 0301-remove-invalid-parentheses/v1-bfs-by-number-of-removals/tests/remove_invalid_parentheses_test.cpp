#include "../src/remove_invalid_parentheses.hpp"

#include <algorithm>
#include <string>
#include <vector>

#include "check.hpp"

static RemoveInvalidParentheses solution;

static std::vector<std::string> sorted(const std::vector<std::string>& l) {
    std::vector<std::string> c = l;
    std::sort(c.begin(), c.end());
    return c;
}

TEST(examples) {
    expectEqual({"(())()", "()()()"}, sorted(solution.removeInvalidParentheses("()())()")));
    expectEqual({"(a())()", "(a)()()"}, sorted(solution.removeInvalidParentheses("(a)())()")));
    expectEqual({""}, solution.removeInvalidParentheses(")("));
    expectEqual({"x"}, solution.removeInvalidParentheses("x("));
    expectEqual({"()"}, solution.removeInvalidParentheses("()"));
    expectEqual({"(())"}, sorted(solution.removeInvalidParentheses("((())")));
}
