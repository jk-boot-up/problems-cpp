#include "../src/all_one.hpp"

#include "check.hpp"

TEST(examples) {
    AllOne a;
    expectEqual("", a.getMaxKey());
    a.inc("hello");
    a.inc("hello");
    expectEqual("hello", a.getMaxKey());
    expectEqual("hello", a.getMinKey());
    a.inc("leet");
    expectEqual("hello", a.getMaxKey());
    expectEqual("leet", a.getMinKey());
    a.dec("leet");
    expectEqual("hello", a.getMinKey());
    a.inc("x");
    a.inc("x");
    a.inc("x");
    a.dec("hello");
    expectEqual("x", a.getMaxKey());
    expectEqual("hello", a.getMinKey());
    a.dec("hello");
    a.dec("x");
    expectEqual("x", a.getMinKey());
}
