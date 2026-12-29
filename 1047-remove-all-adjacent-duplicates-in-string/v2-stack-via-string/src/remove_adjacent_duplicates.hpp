#pragma once

#include <iterator>
#include <string>

class RemoveAdjacentDuplicates {
public:
    std::string removeDuplicates(const std::string& s) {
        std::string sb;
        for (char c : s) {
            int last = std::ssize(sb) - 1;
            if (last >= 0 && sb[last] == c) sb.erase(last, 1);
            else sb += c;
        }
        return sb;
    }
};
