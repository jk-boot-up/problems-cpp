#include "../src/missing_and_repeated.hpp"

#include "check.hpp"

static MissingAndRepeated solution;

TEST(examples) {
    expectEqual({2, 4}, solution.findMissingAndRepeatedValues({{1, 3}, {2, 2}}));
    expectEqual({9, 5}, solution.findMissingAndRepeatedValues({{9, 1, 7}, {8, 9, 2}, {3, 4, 6}}));
    expectEqual({1, 4}, solution.findMissingAndRepeatedValues({{1, 1}, {2, 3}}));
}
