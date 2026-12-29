#pragma once

#include <string>

class ToLowerCase {
public:
    std::string toLowerCase(const std::string& s) {
        std::string large = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
        std::string small = "abcdefghijklmnopqrstuvwxyz";
        std::string out;
        for (char c : s) {
            int i = static_cast<int>(large.find(c));
            out += i < 0 ? c : small[i];
        }
        return out;
    }
};
