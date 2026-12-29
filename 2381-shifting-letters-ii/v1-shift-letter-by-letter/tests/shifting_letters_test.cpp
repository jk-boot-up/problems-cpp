#include "../src/shifting_letters.hpp"

#include "check.hpp"

static ShiftingLetters solution;

TEST(examples) {
    expectEqual("ace", solution.shiftingLetters("abc", {{0, 1, 0}, {1, 2, 1}, {0, 2, 1}}));
    expectEqual("catz", solution.shiftingLetters("dztz", {{0, 0, 0}, {1, 1, 1}}));
    expectEqual("za", solution.shiftingLetters("az", {{0, 0, 0}, {1, 1, 1}}));
}
