#include "../src/task_manager.hpp"

#include "check.hpp"

TEST(examples) {
    TaskManager m({{1, 101, 10}, {2, 102, 20}, {3, 103, 15}});
    m.add(4, 104, 5);
    m.edit(102, 8);
    expectEqual(3, m.execTop());
    m.rmv(101);
    m.add(5, 105, 15);
    expectEqual(5, m.execTop());
    m.edit(104, 8);
    expectEqual(4, m.execTop());
    expectEqual(2, m.execTop());
    expectEqual(-1, m.execTop());
}
