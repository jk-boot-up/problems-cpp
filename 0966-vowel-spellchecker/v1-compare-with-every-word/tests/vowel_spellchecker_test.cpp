#include "../src/vowel_spellchecker.hpp"

#include "check.hpp"

static VowelSpellchecker solution;

TEST(examples) {
    expectEqual({"kite", "KiTe", "KiTe", "Hare", "hare", "", "", "KiTe", "", "KiTe"},
                solution.spellchecker({"KiTe", "kite", "hare", "Hare"}, {"kite", "Kite", "KiTe", "Hare", "HARE", "Hear",
                                                                         "hear", "keti", "keet", "keto"}));
    expectEqual({"yellow"}, solution.spellchecker({"yellow"}, {"YellOw"}));
}
