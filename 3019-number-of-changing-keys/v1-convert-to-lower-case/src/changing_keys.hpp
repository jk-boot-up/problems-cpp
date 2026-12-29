#pragma once

#include <iterator>
#include <string>

#include "string_utils.hpp"

class ChangingKeys {
public:
    int countKeyChanges(const std::string& s) {
        std::string keys = toLowerCase(s);
        int changes = 0;
        for (int i = 1; i < std::ssize(keys); ++i)
            if (keys[i] != keys[i - 1]) ++changes;
        return changes;
    }
};
