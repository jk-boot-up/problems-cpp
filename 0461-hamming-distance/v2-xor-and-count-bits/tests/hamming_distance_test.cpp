#include "../src/hamming_distance.hpp"

#include "check.hpp"

static HammingDistance solution;

static void distance(int x, int y, int expected) { expectEqual(expected, solution.hammingDistance(x, y)); }

TEST(distanceTable) {
    distance(1, 4, 2);
    distance(3, 1, 1);
    distance(0, 0, 0);
    distance(0, 2147483647, 31);
    distance(7, 7, 0);
    distance(93, 73, 2);
}
