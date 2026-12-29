#include "../src/backspace_string_compare.hpp"

#include <string>

#include "check.hpp"

static BackspaceStringCompare solution;

static void compares(const std::string& s, const std::string& t, bool expected) {
    expectEqual(expected, solution.backspaceCompare(s, t));
}

TEST(comparesTable) {
    compares("ab#c", "ad#c", true);
    compares("ab##", "c#d#", true);
    compares("a#c", "b", false);
    compares("bxj##tw", "bxo#j##tw", true);
}
