#include "../src/validate_ip_address.hpp"

#include "check.hpp"

static ValidateIPAddress solution;

TEST(examples) {
    expectEqual("IPv4", solution.validIPAddress("172.16.254.1"));
    expectEqual("IPv6", solution.validIPAddress("2001:0db8:85a3:0:0:8A2E:0370:7334"));
    expectEqual("Neither", solution.validIPAddress("256.256.256.256"));
    expectEqual("Neither", solution.validIPAddress("192.168.01.1"));
    expectEqual("Neither", solution.validIPAddress("1.1.1.1."));
    expectEqual("Neither", solution.validIPAddress("2001:0db8:85a3::8A2E:037j:7334"));
    expectEqual("Neither", solution.validIPAddress("02001:0db8:85a3:0000:0000:8a2e:0370:7334"));
    expectEqual("IPv4", solution.validIPAddress("0.0.0.0"));
}
