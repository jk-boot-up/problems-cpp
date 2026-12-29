#include "../src/my_circular_queue.hpp"

#include "check.hpp"

TEST(example) {
    MyCircularQueue q(3);
    expectTrue(q.enQueue(1));
    expectTrue(q.enQueue(2));
    expectTrue(q.enQueue(3));
    expectFalse(q.enQueue(4));
    expectEqual(3, q.Rear());
    expectTrue(q.isFull());
    expectTrue(q.deQueue());
    expectTrue(q.enQueue(4));
    expectEqual(4, q.Rear());
    expectEqual(2, q.Front());
}

TEST(emptyQueue) {
    MyCircularQueue q(1);
    expectTrue(q.isEmpty());
    expectEqual(-1, q.Front());
    expectEqual(-1, q.Rear());
    expectFalse(q.deQueue());
    expectTrue(q.enQueue(9));
    expectTrue(q.isFull());
    expectTrue(q.deQueue());
    expectTrue(q.isEmpty());
}
