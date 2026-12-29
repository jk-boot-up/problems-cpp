#include "../src/put_marbles_in_bags.hpp"

#include "check.hpp"

static PutMarblesInBags solution;

TEST(examples) {
    expectEqual(4LL, solution.putMarbles({1, 3, 5, 1}, 2));
    expectEqual(0LL, solution.putMarbles({1, 3}, 2));
    expectEqual(0LL, solution.putMarbles({5, 6, 7}, 1));
    expectEqual(3LL, solution.putMarbles({1, 4, 2, 5, 2}, 3));
}
