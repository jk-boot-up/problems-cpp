#include "../src/my_linked_list.hpp"

#include "check.hpp"

TEST(examples) {
    MyLinkedList l;
    l.addAtHead(1);
    l.addAtTail(3);
    l.addAtIndex(1, 2);
    expectEqual(2, l.get(1));
    l.deleteAtIndex(1);
    expectEqual(3, l.get(1));
    expectEqual(-1, l.get(2));
    l.addAtIndex(5, 9);
    expectEqual(-1, l.get(5));
    l.addAtIndex(2, 7);
    expectEqual(7, l.get(2));
    l.deleteAtIndex(0);
    expectEqual(3, l.get(0));
    l.deleteAtIndex(3);
    expectEqual(7, l.get(1));
}
