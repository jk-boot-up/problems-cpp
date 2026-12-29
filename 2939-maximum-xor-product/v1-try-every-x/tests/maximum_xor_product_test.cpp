#include "../src/maximum_xor_product.hpp"

#include "check.hpp"

static MaximumXorProduct solution;

TEST(examples) {
    expectEqual(98, solution.maximumXorProduct(12, 5, 4));
    expectEqual(930, solution.maximumXorProduct(6, 7, 5));
    expectEqual(12, solution.maximumXorProduct(1, 6, 3));
    expectEqual(30, solution.maximumXorProduct(5, 6, 0));
}
