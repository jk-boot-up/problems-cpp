#include "../src/active_section_trade.hpp"

#include "check.hpp"

static ActiveSectionTrade solution;

TEST(examples) {
    expectEqual(1, solution.maxActiveSectionsAfterTrade("01"));
    expectEqual(4, solution.maxActiveSectionsAfterTrade("0100"));
    expectEqual(7, solution.maxActiveSectionsAfterTrade("1000100"));
    expectEqual(4, solution.maxActiveSectionsAfterTrade("01010"));
    expectEqual(0, solution.maxActiveSectionsAfterTrade("000"));
}
