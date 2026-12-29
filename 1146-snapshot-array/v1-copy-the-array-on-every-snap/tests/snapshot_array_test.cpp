#include "../src/snapshot_array.hpp"

#include "check.hpp"

TEST(examples) {
    SnapshotArray a(3);
    a.set(0, 5);
    expectEqual(0, a.snap());
    a.set(0, 6);
    expectEqual(5, a.get(0, 0));
    expectEqual(1, a.snap());
    expectEqual(2, a.snap());
    a.set(0, 9);
    expectEqual(6, a.get(0, 2));
    expectEqual(0, a.get(1, 2));
    expectEqual(3, a.snap());
    expectEqual(9, a.get(0, 3));
}
