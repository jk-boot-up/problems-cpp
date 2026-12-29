#include "../src/freq_stack.hpp"

#include <vector>

#include "check.hpp"

TEST(examples) {
    FreqStack s;
    for (int x : std::vector<int>{5, 7, 5, 7, 4, 5}) s.push(x);
    expectEqual(5, s.pop());
    expectEqual(7, s.pop());
    expectEqual(5, s.pop());
    expectEqual(4, s.pop());
    s.push(7);
    expectEqual(7, s.pop());
    expectEqual(7, s.pop());
    expectEqual(5, s.pop());
}
