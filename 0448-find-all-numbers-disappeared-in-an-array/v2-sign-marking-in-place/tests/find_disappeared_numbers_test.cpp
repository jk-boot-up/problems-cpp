#include "../src/find_disappeared_numbers.hpp"

#include "check.hpp"

static FindDisappearedNumbers solution;

TEST(examples) {
    expectEqual({5, 6}, solution.findDisappearedNumbers({4, 3, 2, 7, 8, 2, 3, 1}));
    expectEqual({2}, solution.findDisappearedNumbers({1, 1}));
}
