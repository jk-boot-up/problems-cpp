#include "../src/add_to_array_form.hpp"

#include "check.hpp"

static AddToArrayForm solution;

TEST(examples) {
    expectEqual({1, 2, 3, 4}, solution.addToArrayForm({1, 2, 0, 0}, 34));
    expectEqual({4, 5, 5}, solution.addToArrayForm({2, 7, 4}, 181));
    expectEqual({1, 0, 2, 1}, solution.addToArrayForm({2, 1, 5}, 806));
    expectEqual({1, 0, 0, 0, 0}, solution.addToArrayForm({0}, 10000));
}
