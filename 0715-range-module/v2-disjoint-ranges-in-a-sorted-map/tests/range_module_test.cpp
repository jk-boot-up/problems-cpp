#include "../src/range_module.hpp"

#include "check.hpp"

TEST(examples) {
    RangeModule m;
    m.addRange(10, 20);
    m.removeRange(14, 16);
    expectTrue(m.queryRange(10, 14));
    expectFalse(m.queryRange(13, 15));
    expectTrue(m.queryRange(16, 17));
    m.addRange(14, 16);
    expectTrue(m.queryRange(10, 20));
    m.addRange(30, 40);
    m.addRange(15, 35);
    expectTrue(m.queryRange(10, 40));
    m.removeRange(5, 12);
    expectFalse(m.queryRange(11, 13));
    expectTrue(m.queryRange(12, 40));
    m.removeRange(1, 100);
    expectFalse(m.queryRange(20, 21));
}
