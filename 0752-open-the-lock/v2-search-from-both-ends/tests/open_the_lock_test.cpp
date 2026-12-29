#include "../src/open_the_lock.hpp"

#include "check.hpp"

static OpenTheLock solution;

TEST(examples) {
    expectEqual(6, solution.openLock({"0201", "0101", "0102", "1212", "2002"}, "0202"));
    expectEqual(1, solution.openLock({"8888"}, "0009"));
    expectEqual(-1, solution.openLock({"8887", "8889", "8878", "8898", "8788", "8988", "7888", "9888"}, "8888"));
    expectEqual(-1, solution.openLock({"0000"}, "8888"));
    expectEqual(0, solution.openLock({"1111"}, "0000"));
    expectEqual(20, solution.openLock({}, "5555"));
}
