#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class SplitMessage {
public:
    std::vector<std::string> splitMessage(const std::string& message, int limit) {
        int parts = 0, digits = 0;  // digits of all numbers 1 .. parts
        while (true) {
            ++parts;
            int length = std::ssize(std::to_string(parts));
            digits += length;
            if (3 + 2 * length >= limit) return {};
            if (parts * (limit - 3 - length) - digits >= std::ssize(message)) break;
        }
        std::vector<std::string> out(parts);
        for (int i = 1, from = 0; i <= parts; ++i) {
            std::string suffix = std::string("<") + std::to_string(i) + "/" + std::to_string(parts) + ">";
            int to = std::min(static_cast<int>(message.size()), from + limit - static_cast<int>(suffix.size()));
            out[i - 1] = message.substr(from, to - from) + suffix;
            from = to;
        }
        return out;
    }
};
