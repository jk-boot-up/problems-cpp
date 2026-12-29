#include "../src/find_sum_pairs.hpp"

#include "check.hpp"

TEST(examples) {
    FindSumPairs p({1, 1, 2, 2, 2, 3}, {1, 4, 5, 2, 5, 4});
    expectEqual(8, p.count(7));
    p.add(3, 2);
    expectEqual(2, p.count(8));
    expectEqual(1, p.count(4));
    p.add(0, 1);
    p.add(1, 1);
    expectEqual(11, p.count(7));
}
