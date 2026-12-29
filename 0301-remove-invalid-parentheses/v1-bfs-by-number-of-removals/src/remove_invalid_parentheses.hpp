#pragma once

#include <iterator>
#include <string>
#include <utility>
#include <vector>

#include "my_hash_set.hpp"

class RemoveInvalidParentheses {
public:
    std::vector<std::string> removeInvalidParentheses(const std::string& s) {
        MyHashSet<std::string> seen;
        std::vector<std::string> level = {s};
        seen.insert(s);
        while (true) {
            std::vector<std::string> out;
            for (const std::string& t : level)
                if (valid(t)) out.push_back(t);
            if (!out.empty()) return out;
            std::vector<std::string> next;
            for (const std::string& t : level)
                for (int i = 0; i < std::ssize(t); ++i) {
                    char c = t[i];
                    if (c != '(' && c != ')') continue;
                    std::string u = t.substr(0, i) + t.substr(i + 1);
                    if (seen.insert(u)) next.push_back(u);
                }
            level = std::move(next);
        }
    }

private:
    bool valid(const std::string& s) {
        int depth = 0;
        for (char c : s) {
            if (c == '(') ++depth;
            else if (c == ')' && --depth < 0) return false;
        }
        return depth == 0;
    }
};
