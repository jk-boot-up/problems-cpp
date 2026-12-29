#include "../src/product_of_numbers.hpp"

#include <vector>

#include "check.hpp"

TEST(examples) {
    ProductOfNumbers p;
    for (int x : std::vector<int>{3, 0, 2, 5, 4}) p.add(x);
    expectEqual(20, p.getProduct(2));
    expectEqual(40, p.getProduct(3));
    expectEqual(0, p.getProduct(4));
    p.add(8);
    expectEqual(32, p.getProduct(2));
}
