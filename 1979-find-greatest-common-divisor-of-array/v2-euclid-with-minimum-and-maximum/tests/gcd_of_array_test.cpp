#include "../src/gcd_of_array.hpp"

#include "check.hpp"

static GcdOfArray solution;

TEST(examples) {
    expectEqual(2, solution.findGCD({2, 5, 6, 9, 10}));
    expectEqual(1, solution.findGCD({7, 5, 6, 8, 3}));
    expectEqual(3, solution.findGCD({3, 3}));
}
