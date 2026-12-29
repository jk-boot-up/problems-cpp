#include "../src/time_map.hpp"

#include "check.hpp"

TEST(example) {
    TimeMap m;
    m.set("foo", "bar", 1);
    expectEqual("bar", m.get("foo", 1));
    expectEqual("bar", m.get("foo", 3));
    m.set("foo", "bar2", 4);
    expectEqual("bar2", m.get("foo", 4));
    expectEqual("bar2", m.get("foo", 5));
    expectEqual("", m.get("foo", 0));
    expectEqual("", m.get("missing", 9));
}
