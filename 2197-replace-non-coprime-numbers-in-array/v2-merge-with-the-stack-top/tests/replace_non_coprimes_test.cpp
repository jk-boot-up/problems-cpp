#include "../src/replace_non_coprimes.hpp"

#include "check.hpp"

static ReplaceNonCoprimes solution;

TEST(examples) {
    expectEqual({12, 7, 6}, solution.replaceNonCoprimes({6, 4, 3, 2, 7, 6, 2}));
    expectEqual({2, 1, 1, 3}, solution.replaceNonCoprimes({2, 2, 1, 1, 3, 3, 3}));
    expectEqual({5}, solution.replaceNonCoprimes({5}));
    expectEqual({60}, solution.replaceNonCoprimes({4, 3, 5, 60}));
}
