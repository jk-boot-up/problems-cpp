#include "../src/authentication_manager.hpp"

#include "check.hpp"

TEST(examples) {
    AuthenticationManager m(5);
    m.renew("aaa", 1);
    m.generate("aaa", 2);
    expectEqual(1, m.countUnexpiredTokens(6));
    m.generate("bbb", 7);
    m.renew("aaa", 8);
    m.renew("bbb", 10);
    expectEqual(0, m.countUnexpiredTokens(15));
    m.generate("c", 16);
    m.renew("c", 18);
    expectEqual(1, m.countUnexpiredTokens(21));
    expectEqual(0, m.countUnexpiredTokens(23));
}
