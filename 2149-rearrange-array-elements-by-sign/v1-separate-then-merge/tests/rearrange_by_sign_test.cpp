#include "../src/rearrange_by_sign.hpp"

#include "check.hpp"

static RearrangeBySign solution;

TEST(examples) {
    expectEqual({3, -2, 1, -5, 2, -4}, solution.rearrangeArray({3, 1, -2, -5, 2, -4}));
    expectEqual({1, -1}, solution.rearrangeArray({-1, 1}));
    expectEqual({5, -1, 6, -2}, solution.rearrangeArray({-1, -2, 5, 6}));
}
