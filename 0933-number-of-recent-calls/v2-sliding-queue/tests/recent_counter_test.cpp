#include "../src/recent_counter.hpp"

#include "check.hpp"

TEST(example) {
    RecentCounter r;
    expectEqual(1, r.ping(1));
    expectEqual(2, r.ping(100));
    expectEqual(3, r.ping(3001));
    expectEqual(3, r.ping(3002));
}
