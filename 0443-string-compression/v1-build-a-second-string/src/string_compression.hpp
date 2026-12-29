#pragma once

#include <iterator>
#include <string>

class StringCompression {
public:
    int compress(std::string& chars) {
        std::string out;
        int run = 0;
        for (int i = 0; i < std::ssize(chars); ++i) {
            ++run;
            if (i + 1 < std::ssize(chars) && chars[i + 1] == chars[i]) continue;
            out += chars[i];
            if (run > 1) out += std::to_string(run);
            run = 0;
        }
        for (int i = 0; i < std::ssize(out); ++i) chars[i] = out[i];
        return std::ssize(out);
    }
};
