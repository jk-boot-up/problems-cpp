#pragma once

#include <iterator>
#include <string>

class ChangingKeys {
public:
    int countKeyChanges(const std::string& s) {
        int changes = 0;
        for (int i = 1; i < std::ssize(s); ++i)
            if (((s[i] ^ s[i - 1]) & 31) != 0) ++changes;
        return changes;
    }
};
