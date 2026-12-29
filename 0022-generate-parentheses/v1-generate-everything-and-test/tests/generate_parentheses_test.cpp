#include "../src/generate_parentheses.hpp"

#include <iterator>

#include "check.hpp"

static GenerateParentheses solution;

TEST(three) { expectEqual({"((()))", "(()())", "(())()", "()(())", "()()()"}, solution.generateParenthesis(3)); }

TEST(one) { expectEqual({"()"}, solution.generateParenthesis(1)); }

TEST(catalanCount) { expectEqual(1430, std::ssize(solution.generateParenthesis(8))); }
