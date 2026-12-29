#include "../src/decode_string.hpp"

#include <string>

#include "check.hpp"

static DecodeString solution;

static void decodes(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.decodeString(s));
}

TEST(decodesTable) {
    decodes("3[a]2[bc]", "aaabcbc");
    decodes("3[a2[c]]", "accaccacc");
    decodes("2[abc]3[cd]ef", "abcabccdcdcdef");
    decodes("10[a]", "aaaaaaaaaa");
}
