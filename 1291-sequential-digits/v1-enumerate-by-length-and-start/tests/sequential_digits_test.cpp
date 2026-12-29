#include "../src/sequential_digits.hpp"

#include <iterator>

#include "check.hpp"

static SequentialDigits solution;

TEST(examples) {
    expectEqual({123, 234}, solution.sequentialDigits(100, 300));
    expectEqual({1234, 2345, 3456, 4567, 5678, 6789, 12345}, solution.sequentialDigits(1000, 13000));
    expectEqual(36, std::ssize(solution.sequentialDigits(10, 1'000'000'000)));
    expectEqual({}, solution.sequentialDigits(58, 66));
}
