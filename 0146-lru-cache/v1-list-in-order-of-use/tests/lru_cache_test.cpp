#include "../src/lru_cache.hpp"

#include "check.hpp"

TEST(example) {
    LRUCache c(2);
    c.put(1, 1);
    c.put(2, 2);
    expectEqual(1, c.get(1));
    c.put(3, 3);
    expectEqual(-1, c.get(2));
    c.put(4, 4);
    expectEqual(-1, c.get(1));
    expectEqual(3, c.get(3));
    expectEqual(4, c.get(4));
}

TEST(updateRefreshesRecency) {
    LRUCache c(2);
    c.put(1, 1);
    c.put(2, 2);
    c.put(1, 10);
    c.put(3, 3);
    expectEqual(10, c.get(1));
    expectEqual(-1, c.get(2));
}
