#include "../src/largest_number.hpp"

#include "check.hpp"

static LargestNumber solution;

TEST(examples) {
    expectEqual("210", solution.largestNumber({10, 2}));
    expectEqual("9534330", solution.largestNumber({3, 30, 34, 5, 9}));
    expectEqual("0", solution.largestNumber({0, 0}));
    expectEqual("1", solution.largestNumber({1}));
    expectEqual("43243432", solution.largestNumber({432, 43243}));
}
