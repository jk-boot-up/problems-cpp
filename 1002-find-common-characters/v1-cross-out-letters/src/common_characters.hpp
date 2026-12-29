#pragma once

#include <iterator>
#include <string>
#include <vector>

class CommonCharacters {
public:
    std::vector<std::string> commonChars(const std::vector<std::string>& words) {
        std::vector<std::string> rest(words.size());
        for (int i = 0; i < std::ssize(words); ++i) rest[i] = words[i];
        std::vector<std::string> out;
        for (char c : words[0]) {
            std::string letter = std::string(1, c);
            bool everywhere = true;
            for (std::string& r : rest) {
                int at = static_cast<int>(r.find(letter));
                if (at < 0) everywhere = false;
                else r.erase(at, 1);
            }
            if (everywhere) out.push_back(letter);
        }
        return out;
    }
};
