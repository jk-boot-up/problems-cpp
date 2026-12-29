#include "../src/defang_ip_address.hpp"

#include "check.hpp"

static DefangIpAddress solution;

TEST(examples) {
    expectEqual("1[.]1[.]1[.]1", solution.defangIPaddr("1.1.1.1"));
    expectEqual("255[.]100[.]50[.]0", solution.defangIPaddr("255.100.50.0"));
}
