#include "../src/string_compression.hpp"

#include <string>

#include "check.hpp"

static StringCompression solution;

static std::string run(const std::string& s) {
    std::string c = s;
    return c.substr(0, solution.compress(c));
}

TEST(examples) {
    expectEqual("a2b2c3", run("aabbccc"));
    expectEqual("a", run("a"));
    expectEqual("ab12", run("abbbbbbbbbbbb"));
}
