#include "../src/zigzag_conversion.hpp"

#include "check.hpp"

static ZigzagConversion solution;

TEST(threeRows) { expectEqual("PAHNAPLSIIGYIR", solution.convert("PAYPALISHIRING", 3)); }

TEST(fourRows) { expectEqual("PINALSIGYAHRPI", solution.convert("PAYPALISHIRING", 4)); }

TEST(oneRow) { expectEqual("AB", solution.convert("AB", 1)); }
