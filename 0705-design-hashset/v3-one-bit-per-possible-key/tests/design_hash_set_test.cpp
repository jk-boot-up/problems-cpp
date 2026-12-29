#include "../src/design_hash_set.hpp"

#include "check.hpp"

TEST(example) {
    DesignHashSet s;
    s.add(1);
    s.add(2);
    expectTrue(s.contains(1));
    expectFalse(s.contains(3));
    s.add(2);
    expectTrue(s.contains(2));
    s.remove(2);
    expectFalse(s.contains(2));
    s.remove(42);
}

TEST(many) {
    DesignHashSet s;
    for (int k = 0; k < 3000; ++k) s.add(k * 32);
    for (int k = 0; k < 3000; ++k) expectTrue(s.contains(k * 32));
    expectFalse(s.contains(1));
}
