#include "../src/to_lower_case.hpp"

#include <string>

#include "check.hpp"

static ToLowerCase solution;

static void lowers(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.toLowerCase(s));
}

TEST(lowersTable) {
    lowers("Hello", "hello");
    lowers("here", "here");
    lowers("LOVELY", "lovely");
    lowers("A1-Z", "a1-z");
}
