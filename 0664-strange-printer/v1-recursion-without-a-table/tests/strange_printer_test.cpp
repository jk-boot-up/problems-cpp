#include "../src/strange_printer.hpp"

#include "check.hpp"

static StrangePrinter solution;

TEST(examples) {
    expectEqual(2, solution.strangePrinter("aaabbb"));
    expectEqual(2, solution.strangePrinter("aba"));
    expectEqual(3, solution.strangePrinter("abcba"));
    expectEqual(1, solution.strangePrinter("zzzz"));
    expectEqual(5, solution.strangePrinter("abcabc"));
}
