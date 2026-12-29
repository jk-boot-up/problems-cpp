#include "../src/find_the_difference.hpp"

#include "check.hpp"

static FindTheDifference solution;

TEST(examples) {
    expectEqual('e', solution.findTheDifference("abcd", "abcde"));
    expectEqual('y', solution.findTheDifference("", "y"));
    expectEqual('a', solution.findTheDifference("a", "aa"));
}
