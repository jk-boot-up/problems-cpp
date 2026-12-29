#include "../src/bulls_and_cows.hpp"

#include <string>

#include "check.hpp"

static BullsAndCows solution;

static void hints(const std::string& secret, const std::string& guess, const std::string& expected) {
    expectEqual(expected, solution.getHint(secret, guess));
}

TEST(hintsTable) {
    hints("1807", "7810", "1A3B");
    hints("1123", "0111", "1A1B");
    hints("1", "0", "0A0B");
    hints("1", "1", "1A0B");
    hints("1122", "2211", "0A4B");
    hints("1122", "1222", "3A0B");
}
