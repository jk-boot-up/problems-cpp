#include "../src/reverse_bits.hpp"

#include <climits>

#include "check.hpp"

static ReverseBits solution;

TEST(example1) { expectEqual(964176192, solution.reverseBits(43261596)); }

TEST(highBit) { expectEqual(-1073741825, solution.reverseBits(0b11111111111111111111111111111101)); }

TEST(one) { expectEqual(INT_MIN, solution.reverseBits(1)); }
