#include "../src/prefix_common_array.hpp"

#include "check.hpp"

static PrefixCommonArray solution;

TEST(examples) {
    expectEqual({0, 2, 3, 4}, solution.findThePrefixCommonArray({1, 3, 2, 4}, {3, 1, 2, 4}));
    expectEqual({0, 1, 3}, solution.findThePrefixCommonArray({2, 3, 1}, {3, 1, 2}));
    expectEqual({1}, solution.findThePrefixCommonArray({1}, {1}));
}
