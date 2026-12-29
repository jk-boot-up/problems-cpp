#include "../src/lfu_cache.hpp"

#include "check.hpp"

TEST(examples) {
    LFUCache c(2);
    c.put(1, 1);
    c.put(2, 2);
    expectEqual(1, c.get(1));
    c.put(3, 3);
    expectEqual(-1, c.get(2));
    expectEqual(3, c.get(3));
    c.put(4, 4);
    expectEqual(-1, c.get(1));
    expectEqual(3, c.get(3));
    expectEqual(4, c.get(4));
    LFUCache one(1);
    one.put(5, 1);
    one.put(5, 2);
    expectEqual(2, one.get(5));
    one.put(6, 9);
    expectEqual(-1, one.get(5));
}
