#include "../src/count_intervals.hpp"

#include "check.hpp"

TEST(examples) {
    CountIntervals c;
    expectEqual(0, c.count());
    c.add(2, 3);
    c.add(7, 10);
    expectEqual(6, c.count());
    c.add(5, 8);
    expectEqual(8, c.count());
    c.add(1, 20);
    expectEqual(20, c.count());
    c.add(4, 5);
    expectEqual(20, c.count());
    c.add(1000000000, 1000000000);
    expectEqual(21, c.count());
}
