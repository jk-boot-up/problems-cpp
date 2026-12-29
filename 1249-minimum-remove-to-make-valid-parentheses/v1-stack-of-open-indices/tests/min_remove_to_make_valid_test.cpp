#include "../src/min_remove_to_make_valid.hpp"

#include <string>

#include "check.hpp"

static MinRemoveToMakeValid solution;

static void removes(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.minRemoveToMakeValid(s));
}

TEST(removesTable) {
    removes("lee(t(c)o)de)", "lee(t(c)o)de");
    removes("a)b(c)d", "ab(c)d");
    removes("))((", "");
    removes("(a(b(c)d)", "a(b(c)d)");
    removes("abc", "abc");
    removes("())", "()");
}
