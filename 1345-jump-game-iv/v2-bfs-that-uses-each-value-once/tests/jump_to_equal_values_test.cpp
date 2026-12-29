#include "../src/jump_to_equal_values.hpp"

#include "check.hpp"

static JumpToEqualValues solution;

TEST(examples) {
    expectEqual(3, solution.minJumps({100, -23, -23, 404, 100, 23, 23, 23, 3, 404}));
    expectEqual(0, solution.minJumps({7}));
    expectEqual(1, solution.minJumps({7, 6, 9, 6, 9, 6, 9, 7}));
    expectEqual(2, solution.minJumps({6, 1, 9}));
    expectEqual(3, solution.minJumps({11, 22, 7, 7, 7, 7, 7, 7, 7, 22, 13}));
}
