#include "../src/binary_watch.hpp"

#include <iterator>
#include <set>
#include <string>

#include "check.hpp"

static BinaryWatch solution;

TEST(examples) {
    expectEqual(std::set<std::string>{"0:01", "0:02", "0:04", "0:08", "0:16", "0:32", "1:00", "2:00", "4:00", "8:00"},
                asSet(solution.readBinaryWatch(1)));
    expectEqual({}, solution.readBinaryWatch(9));
    expectEqual({"0:00"}, solution.readBinaryWatch(0));
    expectEqual(44, std::ssize(solution.readBinaryWatch(2)));
}
