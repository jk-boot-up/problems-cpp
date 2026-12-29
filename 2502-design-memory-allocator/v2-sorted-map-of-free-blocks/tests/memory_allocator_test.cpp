#include "../src/memory_allocator.hpp"

#include "check.hpp"

TEST(examples) {
    MemoryAllocator m(10);
    expectEqual(0, m.allocate(1, 1));
    expectEqual(1, m.allocate(1, 2));
    expectEqual(2, m.allocate(1, 3));
    expectEqual(1, m.freeMemory(2));
    expectEqual(3, m.allocate(3, 4));
    expectEqual(1, m.allocate(1, 1));
    expectEqual(6, m.allocate(1, 1));
    expectEqual(3, m.freeMemory(1));
    expectEqual(-1, m.allocate(10, 2));
    expectEqual(0, m.freeMemory(7));
    expectEqual(1, m.freeMemory(3));
    expectEqual(3, m.freeMemory(4));
    expectEqual(0, m.allocate(10, 9));
}
