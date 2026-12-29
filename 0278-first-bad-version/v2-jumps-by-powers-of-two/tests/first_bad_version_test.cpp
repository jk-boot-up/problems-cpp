#include "../src/first_bad_version.hpp"

#include <climits>

#include "check.hpp"

static int calls = 0;

static int solve(int n, int bad) {
    calls = 0;
    return FirstBadVersion([bad](int version) {
               ++calls;
               return version >= bad;
           })
        .firstBadVersion(n);
}

TEST(examples) {
    expectEqual(4, solve(5, 4));
    expectEqual(1, solve(1, 1));
    expectEqual(1, solve(10, 1));
    expectEqual(10, solve(10, 10));
}

TEST(hugeRangeUsesFewCalls) {
    expectEqual(1702766719, solve(2126753390, 1702766719));
    expectTrue(calls <= 32);
    expectEqual(INT_MAX, solve(INT_MAX, INT_MAX));
}
