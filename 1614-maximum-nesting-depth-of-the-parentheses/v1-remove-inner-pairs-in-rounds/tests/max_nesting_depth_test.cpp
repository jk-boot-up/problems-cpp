#include "../src/max_nesting_depth.hpp"

#include "check.hpp"

static MaxNestingDepth solution;

TEST(examples) {
    expectEqual(3, solution.maxDepth("(1+(2*3)+((8)/4))+1"));
    expectEqual(3, solution.maxDepth("(1)+((2))+(((3)))"));
    expectEqual(3, solution.maxDepth("()(())((()()))"));
    expectEqual(0, solution.maxDepth("1+2"));
}
