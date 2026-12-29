#include "../src/skiplist.hpp"

#include <vector>

#include "check.hpp"

TEST(examples) {
    Skiplist s;
    s.add(1);
    s.add(2);
    s.add(3);
    expectFalse(s.search(0));
    s.add(4);
    expectTrue(s.search(1));
    expectFalse(s.erase(0));
    expectTrue(s.erase(1));
    expectFalse(s.search(1));
    s.add(3);
    expectTrue(s.erase(3));
    expectTrue(s.search(3));
    expectTrue(s.erase(3));
    expectFalse(s.search(3));
    Random r(5);
    std::vector<int> count(50);
    for (int i = 0; i < 2000; ++i) {
        int x = r.nextInt(50);
        if (r.nextBoolean()) {
            s.add(x);
            ++count[x];
        } else if (s.erase(x)) --count[x];
    }
    for (int x = 5; x < 50; ++x) {
        expectEqual(count[x] > 0, s.search(x));
    }
}
