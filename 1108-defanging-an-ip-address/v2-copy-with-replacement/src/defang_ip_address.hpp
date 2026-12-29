#pragma once

#include <string>

class DefangIpAddress {
public:
    std::string defangIPaddr(const std::string& address) {
        std::string out;
        for (char c : address) {
            if (c == '.') out += "[.]";
            else out += c;
        }
        return out;
    }
};
