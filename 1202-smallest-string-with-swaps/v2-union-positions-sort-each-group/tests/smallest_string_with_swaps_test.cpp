#include "../src/smallest_string_with_swaps.hpp"

#include "check.hpp"

static SmallestStringWithSwaps solution;

TEST(examples) {
    expectEqual("bacd", solution.smallestStringWithSwaps("dcab", {{0, 3}, {1, 2}}));
    expectEqual("abcd", solution.smallestStringWithSwaps("dcab", {{0, 3}, {1, 2}, {0, 2}}));
    expectEqual("abc", solution.smallestStringWithSwaps("cba", {{0, 1}, {1, 2}}));
    expectEqual("zyx", solution.smallestStringWithSwaps("zyx", {}));
}
