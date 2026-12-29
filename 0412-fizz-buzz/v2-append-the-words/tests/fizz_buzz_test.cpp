#include "../src/fizz_buzz.hpp"

#include "check.hpp"

static FizzBuzz solution;

TEST(fifteen) {
    expectEqual({"1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"},
                solution.fizzBuzz(15));
}
