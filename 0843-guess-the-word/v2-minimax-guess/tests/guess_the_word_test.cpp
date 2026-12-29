#include "../src/guess_the_word.hpp"

#include <string>
#include <vector>

#include "check.hpp"

static GuessTheWord solution;

static void check(const std::string& secret, const std::vector<std::string>& words) {
    bool found = false;
    int calls = 0;
    solution.findSecretWord(words, [&](const std::string& word) {
        ++calls;
        int matches = 0;
        for (int i = 0; i < 6; ++i) {
            if (word[i] == secret[i]) ++matches;
        }
        if (matches == 6) found = true;
        return matches;
    });
    expectTrue(found);
    expectTrue(calls <= 10);
}

TEST(examples) {
    check("acckzz", {"acckzz", "ccbazz", "eiowzz", "abcczz"});
    check("hamada", {"hamada", "khaled"});
    check("eiowzz", {"acckzz", "ccbazz", "eiowzz", "abcczz"});
    check("zzzzzz", {"zzzzzz"});
}
