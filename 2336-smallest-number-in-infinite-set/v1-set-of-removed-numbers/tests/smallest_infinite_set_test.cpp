#include "../src/smallest_infinite_set.hpp"

#include "check.hpp"

TEST(example) {
    SmallestInfiniteSet s;
    s.addBack(2);
    expectEqual(1, s.popSmallest());
    expectEqual(2, s.popSmallest());
    expectEqual(3, s.popSmallest());
    s.addBack(1);
    s.addBack(1);
    expectEqual(1, s.popSmallest());
    expectEqual(4, s.popSmallest());
    expectEqual(5, s.popSmallest());
}
