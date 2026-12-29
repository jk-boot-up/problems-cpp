#pragma once

#include <iterator>
#include <string>

class StringCompression {
public:
    int compress(std::string& chars) {
        int write = 0;
        for (int read = 0; read < std::ssize(chars);) {
            char c = chars[read];
            int start = read;
            while (read < std::ssize(chars) && chars[read] == c) ++read;
            chars[write++] = c;
            if (read - start > 1) {
                for (char d : std::to_string(read - start)) chars[write++] = d;
            }
        }
        return write;
    }
};
