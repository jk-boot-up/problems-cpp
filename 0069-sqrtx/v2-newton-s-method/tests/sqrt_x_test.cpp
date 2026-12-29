#include "../src/sqrt_x.hpp"

#include "check.hpp"

static SqrtX solution;

static void roots(int x, int expected) { expectEqual(expected, solution.mySqrt(x)); }

TEST(rootsTable) {
    roots(0, 0);
    roots(1, 1);
    roots(4, 2);
    roots(8, 2);
    roots(15, 3);
    roots(16, 4);
    roots(2147395599, 46339);
    roots(2147483647, 46340);
}
