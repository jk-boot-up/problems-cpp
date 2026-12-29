#include "../src/concatenation_of_array.hpp"

#include "check.hpp"

static ConcatenationOfArray solution;

TEST(examples) {
    expectEqual({1, 2, 1, 1, 2, 1}, solution.getConcatenation({1, 2, 1}));
    expectEqual({1, 3, 2, 1, 1, 3, 2, 1}, solution.getConcatenation({1, 3, 2, 1}));
    expectEqual({9, 9}, solution.getConcatenation({9}));
}
