#pragma once

#include <iterator>
#include <string>

class RemoveOccurrences {
public:
    std::string removeOccurrences(const std::string& s, const std::string& part) {
        std::string text = s;
        for (int i = static_cast<int>(text.find(part)); i >= 0; i = static_cast<int>(text.find(part)))
            text.erase(i, std::ssize(part));
        return text;
    }
};
