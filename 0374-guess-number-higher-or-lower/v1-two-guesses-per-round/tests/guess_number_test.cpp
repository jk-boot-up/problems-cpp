#include "../src/guess_number.hpp"

#include "check.hpp"

static void finds(int n, int pick) { expectEqual(pick, GuessNumber(pick).guessNumber(n)); }

TEST(findsTable) {
    finds(10, 6);
    finds(1, 1);
    finds(2, 2);
    finds(2147483647, 2147483647);
    finds(2126753390, 1702766719);
}
