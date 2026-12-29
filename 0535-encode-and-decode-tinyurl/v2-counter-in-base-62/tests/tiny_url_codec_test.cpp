#include "../src/tiny_url_codec.hpp"

#include <iterator>
#include <string>
#include <vector>

#include "check.hpp"

static TinyUrlCodec solution;

TEST(examples) {
    const std::string url = "https://leetcode.com/problems/design-tinyurl";
    expectEqual(url, solution.decode(solution.encode(url)));
    std::vector<std::string> codes;
    for (int i = 0; i < 200; ++i) codes.push_back(solution.encode(url + "/" + std::to_string(i)));
    for (int i = 0; i < 200; ++i) expectEqual(url + "/" + std::to_string(i), solution.decode(codes[i]));
    expectEqual(200, std::ssize(asSet(codes)));
}
