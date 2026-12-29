#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class SplitMessage {
public:
    std::vector<std::string> splitMessage(const std::string& message, int limit) {
        for (int parts = 1; parts <= std::ssize(message); ++parts) {
            std::vector<std::string> out;
            int from = 0;
            for (int i = 1; i <= parts; ++i) {
                std::string suffix = std::string("<") + std::to_string(i) + "/" + std::to_string(parts) + ">";
                int space = limit - std::ssize(suffix);
                if (space <= 0) return {};
                int to = std::min(static_cast<int>(message.size()), from + space);
                out.push_back(message.substr(from, to - from) + suffix);
                from = to;
            }
            if (from == std::ssize(message)) return out;
        }
        return {};
    }
};
