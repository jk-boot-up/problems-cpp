#pragma once

#include <regex>
#include <string>

class ValidateIPAddress {
public:
    std::string validIPAddress(const std::string& queryIP) {
        static const std::string V4 = "(25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)";
        static const std::string V6 = "[0-9a-fA-F]{1,4}";
        static const std::regex IPV4(V4 + "(\\." + V4 + "){3}");
        static const std::regex IPV6(V6 + "(:" + V6 + "){7}");
        if (std::regex_match(queryIP, IPV4)) return "IPv4";
        if (std::regex_match(queryIP, IPV6)) return "IPv6";
        return "Neither";
    }
};
