#include "../src/spreadsheet.hpp"

#include "check.hpp"

TEST(examples) {
    Spreadsheet s(3);
    expectEqual(12, s.getValue("=5+7"));
    s.setCell("A1", 10);
    expectEqual(16, s.getValue("=A1+6"));
    s.setCell("B2", 15);
    expectEqual(25, s.getValue("=A1+B2"));
    s.resetCell("A1");
    expectEqual(15, s.getValue("=A1+B2"));
    expectEqual(0, s.getValue("=C3+Z1"));
}
