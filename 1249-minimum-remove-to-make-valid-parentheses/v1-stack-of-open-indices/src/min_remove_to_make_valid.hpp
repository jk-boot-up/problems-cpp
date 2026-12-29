#pragma once

#include <deque>
#include <iterator>
#include <string>
#include <vector>

class MinRemoveToMakeValid {
public:
    std::string minRemoveToMakeValid(const std::string& s) {
        std::vector<bool> remove(s.size());
        std::deque<int> open;
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            if (c == '(') open.push_front(i);
            else if (c == ')') {
                if (open.empty()) remove[i] = true;
                else open.pop_front();
            }
        }
        for (int i : open) remove[i] = true;
        std::string sb;
        for (int i = 0; i < std::ssize(s); ++i)
            if (!remove[i]) sb += s[i];
        return sb;
    }
};
