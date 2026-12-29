#include "../src/shopping_offers.hpp"

#include "check.hpp"

static ShoppingOffers solution;

TEST(examples) {
    expectEqual(14, solution.shoppingOffers({2, 5}, {{3, 0, 5}, {1, 2, 10}}, {3, 2}));
    expectEqual(11, solution.shoppingOffers({2, 3, 4}, {{1, 1, 0, 4}, {2, 2, 1, 9}}, {1, 2, 1}));
    expectEqual(6, solution.shoppingOffers({3}, {{2, 9}}, {2}));
}
