#include "../src/design_hash_map.hpp"

#include "check.hpp"

TEST(example) {
    DesignHashMap m;
    m.put(1, 1);
    m.put(2, 2);
    expectEqual(1, m.get(1));
    expectEqual(-1, m.get(3));
    m.put(2, 1);
    expectEqual(1, m.get(2));
    m.remove(2);
    expectEqual(-1, m.get(2));
}

TEST(manyKeysAndCollisions) {
    DesignHashMap m;
    for (int k = 0; k < 5000; ++k) m.put(k * 16, k);
    for (int k = 0; k < 5000; ++k) expectEqual(k, m.get(k * 16));
    for (int k = 0; k < 5000; k += 2) m.remove(k * 16);
    expectEqual(-1, m.get(0));
    expectEqual(1, m.get(16));
}
