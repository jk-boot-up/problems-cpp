#include "../src/alien_dictionary.hpp"

#include "check.hpp"

static AlienDictionary solution;

TEST(examples) {
    expectTrue(solution.isAlienSorted({"hello", "leetcode"}, "hlabcdefgijkmnopqrstuvwxyz"));
    expectFalse(solution.isAlienSorted({"word", "world", "row"}, "worldabcefghijkmnpqstuvxyz"));
    expectFalse(solution.isAlienSorted({"apple", "app"}, "abcdefghijklmnopqrstuvwxyz"));
    expectTrue(solution.isAlienSorted({"app", "apple"}, "abcdefghijklmnopqrstuvwxyz"));
}
