#include "../src/minimum_replacements.hpp"

#include "check.hpp"

static MinimumReplacements solution;

TEST(examples) {
    expectEqual(2LL, solution.minimumReplacement({3, 9, 3}));
    expectEqual(0LL, solution.minimumReplacement({1, 2, 3, 4, 5}));
    expectEqual(6LL, solution.minimumReplacement({12, 9, 7, 6, 17, 19, 21}));
    expectEqual(99999LL, solution.minimumReplacement({100000, 1}));
}
