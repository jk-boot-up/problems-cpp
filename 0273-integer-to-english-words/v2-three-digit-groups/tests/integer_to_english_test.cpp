#include "../src/integer_to_english.hpp"

#include <string>

#include "check.hpp"

static IntegerToEnglish solution;

static void words(int num, const std::string& expected) { expectEqual(expected, solution.numberToWords(num)); }

TEST(wordsTable) {
    words(0, "Zero");
    words(5, "Five");
    words(13, "Thirteen");
    words(20, "Twenty");
    words(100, "One Hundred");
    words(123, "One Hundred Twenty Three");
    words(12345, "Twelve Thousand Three Hundred Forty Five");
    words(1234567, "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven");
    words(1000000, "One Million");
    words(1000010, "One Million Ten");
    words(2147483647,
          "Two Billion One Hundred Forty Seven Million Four Hundred Eighty Three Thousand Six Hundred Forty Seven");
}
