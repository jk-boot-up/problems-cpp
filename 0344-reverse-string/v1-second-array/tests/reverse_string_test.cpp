#include "../src/reverse_string.hpp"

#include <string>

#include "check.hpp"

static ReverseString solution;

TEST(hello) {
    std::string s = "hello";
    solution.reverseString(s);
    expectEqual("olleh", s);
}

TEST(even) {
    std::string s = "Hannah";
    solution.reverseString(s);
    expectEqual("hannaH", s);
}
