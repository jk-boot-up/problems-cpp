#pragma once

#include <iterator>
#include <string>

class MinStepsAnagram {
public:
    int minSteps(const std::string& s, const std::string& t) {
        std::string left = t;
        for (char c : s) {
            int i = static_cast<int>(left.find(std::string(1, c)));
            if (i >= 0) left.erase(i, 1);
        }
        return std::ssize(left);
    }
};
