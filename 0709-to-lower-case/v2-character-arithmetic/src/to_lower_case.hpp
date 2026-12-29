#pragma once

#include <iterator>
#include <string>

class ToLowerCase {
public:
    std::string toLowerCase(const std::string& s) {
        std::string a = s;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (a[i] >= 'A' && a[i] <= 'Z') a[i] = static_cast<char>(a[i] + ('a' - 'A'));
        }
        return a;
    }
};
