#include "../src/create_maximum_number.hpp"

#include "check.hpp"

static CreateMaximumNumber solution;

TEST(examples) {
    expectEqual({9, 8, 6, 5, 3}, solution.maxNumber({3, 4, 6, 5}, {9, 1, 2, 5, 8, 3}, 5));
    expectEqual({6, 7, 6, 0, 4}, solution.maxNumber({6, 7}, {6, 0, 4}, 5));
    expectEqual({9, 8, 9}, solution.maxNumber({3, 9}, {8, 9}, 3));
    expectEqual({0}, solution.maxNumber({0}, {0}, 1));
}
