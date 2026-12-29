#include "../src/even_number_of_digits.hpp"

#include "check.hpp"

static EvenNumberOfDigits solution;

TEST(examples) {
    expectEqual(2, solution.findNumbers({12, 345, 2, 6, 7896}));
    expectEqual(1, solution.findNumbers({555, 901, 482, 1771}));
    expectEqual(1, solution.findNumbers({100000}));
}
