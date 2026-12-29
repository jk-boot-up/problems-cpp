#include "../src/num_array.hpp"

#include "check.hpp"

TEST(example) {
    NumArray a({-2, 0, 3, -5, 2, -1});
    expectEqual(1, a.sumRange(0, 2));
    expectEqual(-1, a.sumRange(2, 5));
    expectEqual(-3, a.sumRange(0, 5));
    expectEqual(3, a.sumRange(2, 2));
}
