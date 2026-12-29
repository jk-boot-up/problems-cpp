#include "../src/shuffle_the_array.hpp"

#include "check.hpp"

static ShuffleTheArray solution;

TEST(examples) {
    expectEqual({2, 3, 5, 4, 1, 7}, solution.shuffle({2, 5, 1, 3, 4, 7}, 3));
    expectEqual({1, 4, 2, 3, 3, 2, 4, 1}, solution.shuffle({1, 2, 3, 4, 4, 3, 2, 1}, 4));
    expectEqual({1, 2}, solution.shuffle({1, 2}, 1));
}
