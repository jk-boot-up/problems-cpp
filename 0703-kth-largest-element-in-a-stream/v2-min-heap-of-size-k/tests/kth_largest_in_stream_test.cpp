#include "../src/kth_largest_in_stream.hpp"

#include "check.hpp"

TEST(example) {
    KthLargestInStream s(3, {4, 5, 8, 2});
    expectEqual(4, s.add(3));
    expectEqual(5, s.add(5));
    expectEqual(5, s.add(10));
    expectEqual(8, s.add(9));
    expectEqual(8, s.add(4));
}
