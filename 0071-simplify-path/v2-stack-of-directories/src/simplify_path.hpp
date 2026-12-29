#pragma once

#include <string>
#include <vector>

#include "string_utils.hpp"

class SimplifyPath {
public:
    std::string simplifyPath(const std::string& path) {
        std::vector<std::string> stack;
        for (const std::string& part : split(path, '/')) {
            if (part.empty() || part == ".") continue;
            if (part == "..") {
                if (!stack.empty()) stack.pop_back();
            } else {
                stack.push_back(part);
            }
        }
        return "/" + join(stack, "/");
    }
};
