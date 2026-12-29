#include "../src/maximum_xor.hpp"

#include "check.hpp"

static MaximumXor solution;

TEST(examples) {
    expectEqual(28, solution.findMaximumXOR({3, 10, 5, 25, 2, 8}));
    expectEqual(127, solution.findMaximumXOR({14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70}));
    expectEqual(0, solution.findMaximumXOR({7}));
    expectEqual(2147483647, solution.findMaximumXOR({0, 2147483647}));
}
