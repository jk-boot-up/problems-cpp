#pragma once

#include <string>
#include <utility>
#include <vector>

class AlienDictionary {
public:
    bool isAlienSorted(const std::vector<std::string>& words, const std::string& order) {
        std::string last;
        for (const std::string& word : words) {
            std::string now;
            for (char c : word) now += static_cast<char>('a' + order.find(c));
            if (last > now) return false;
            last = std::move(now);
        }
        return true;
    }
};
