#include "../src/largest_good_integer.hpp"

#include "check.hpp"

static LargestGoodInteger solution;

TEST(examples) {
    expectEqual("777", solution.largestGoodInteger("6777133339"));
    expectEqual("000", solution.largestGoodInteger("2300019"));
    expectEqual("", solution.largestGoodInteger("42352338"));
}
