#include "../src/closest_primes.hpp"

#include "check.hpp"

static ClosestPrimes solution;

TEST(examples) {
    expectEqual({11, 13}, solution.closestPrimes(10, 19));
    expectEqual({-1, -1}, solution.closestPrimes(4, 6));
    expectEqual({2, 3}, solution.closestPrimes(1, 1000000));
    expectEqual({29, 31}, solution.closestPrimes(19, 31));
    expectEqual({-1, -1}, solution.closestPrimes(1, 1));
}
