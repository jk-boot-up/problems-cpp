#include "../src/pangram.hpp"

#include "check.hpp"

static Pangram solution;

TEST(examples) {
    expectTrue(solution.checkIfPangram("thequickbrownfoxjumpsoverthelazydog"));
    expectFalse(solution.checkIfPangram("leetcode"));
    expectTrue(solution.checkIfPangram("abcdefghijklmnopqrstuvwxyz"));
}
