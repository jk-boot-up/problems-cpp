#include "../src/mirror_numbers.hpp"

#include "check.hpp"

static MirrorNumbers solution;

TEST(examples) {
    expectEqual(25LL, solution.kMirror(2, 5));
    expectEqual(499LL, solution.kMirror(3, 7));
    expectEqual(20379000LL, solution.kMirror(7, 17));
    expectEqual(227LL, solution.kMirror(9, 9));
}
