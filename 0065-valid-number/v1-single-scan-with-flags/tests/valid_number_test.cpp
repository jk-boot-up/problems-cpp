#include "../src/valid_number.hpp"

#include <string>

#include "check.hpp"

static ValidNumber solution;

static void valid(const std::string& s) { expectTrue(solution.isNumber(s)); }

TEST(validTable) {
    valid("2");
    valid("0089");
    valid("-0.1");
    valid("+3.14");
    valid("4.");
    valid("-.9");
    valid("2e10");
    valid("-90E3");
    valid("3e+7");
    valid("53.5e93");
}

static void invalid(const std::string& s) { expectFalse(solution.isNumber(s)); }

TEST(invalidTable) {
    invalid("abc");
    invalid("1a");
    invalid("1e");
    invalid("e3");
    invalid("99e2.5");
    invalid("--6");
    invalid("-+3");
    invalid("95a54e53");
    invalid(".");
}
