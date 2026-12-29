#include "../src/browser_history.hpp"

#include "check.hpp"

TEST(examples) {
    BrowserHistory b("leetcode.com");
    b.visit("google.com");
    b.visit("facebook.com");
    b.visit("youtube.com");
    expectEqual("facebook.com", b.back(1));
    expectEqual("google.com", b.back(1));
    expectEqual("facebook.com", b.forward(1));
    b.visit("linkedin.com");
    expectEqual("linkedin.com", b.forward(2));
    expectEqual("google.com", b.back(2));
    expectEqual("leetcode.com", b.back(7));
}
