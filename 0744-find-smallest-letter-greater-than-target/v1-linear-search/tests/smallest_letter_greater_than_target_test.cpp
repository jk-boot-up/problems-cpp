#include "../src/smallest_letter_greater_than_target.hpp"

#include "check.hpp"

static SmallestLetterGreaterThanTarget solution;

TEST(examples) {
    expectEqual('c', solution.nextGreatestLetter({'c', 'f', 'j'}, 'a'));
    expectEqual('f', solution.nextGreatestLetter({'c', 'f', 'j'}, 'c'));
    expectEqual('x', solution.nextGreatestLetter({'x', 'x', 'y', 'y'}, 'z'));
}
