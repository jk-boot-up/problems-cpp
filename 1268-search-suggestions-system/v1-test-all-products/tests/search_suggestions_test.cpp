#include "../src/search_suggestions.hpp"

#include <string>
#include <vector>

#include "check.hpp"

static SearchSuggestions solution;

TEST(example) {
    std::vector<std::string> top = {"mobile", "moneypot", "monitor"};
    std::vector<std::string> mouse = {"mouse", "mousepad"};
    expectEqual({top, top, mouse, mouse, mouse},
                solution.suggestedProducts({"mobile", "mouse", "moneypot", "monitor", "mousepad"}, "mouse"));
}

TEST(noMatches) {
    expectEqual({{"havana"}, {"havana"}, {"havana"}, {"havana"}, {"havana"}, {"havana"}},
                solution.suggestedProducts({"havana"}, "havana"));
    expectEqual({{}, {}}, solution.suggestedProducts({"abc"}, "xy"));
}
