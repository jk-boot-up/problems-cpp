#pragma once

#include <string>

#include "string_utils.hpp"

class DefangIpAddress {
public:
    std::string defangIPaddr(const std::string& address) { return replaceAll(address, ".", "[.]"); }
};
