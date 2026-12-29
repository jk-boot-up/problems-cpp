#include "../src/num_matrix.hpp"

#include "check.hpp"

TEST(example) {
    NumMatrix m({{3, 0, 1, 4, 2}, {5, 6, 3, 2, 1}, {1, 2, 0, 1, 5}, {4, 1, 0, 1, 7}, {1, 0, 3, 0, 5}});
    expectEqual(8, m.sumRegion(2, 1, 4, 3));
    expectEqual(11, m.sumRegion(1, 1, 2, 2));
    expectEqual(12, m.sumRegion(1, 2, 2, 4));
    expectEqual(3, m.sumRegion(0, 0, 0, 0));
    expectEqual(58, m.sumRegion(0, 0, 4, 4));
}
