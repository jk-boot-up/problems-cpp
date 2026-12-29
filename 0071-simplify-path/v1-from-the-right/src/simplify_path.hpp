#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class SimplifyPath {
public:
    std::string simplifyPath(const std::string& path) {
        std::vector<std::string> parts = split(path, '/');
        std::vector<std::string> names;  // collected from the last one to the first
        int skip = 0;
        for (int i = std::ssize(parts) - 1; i >= 0; --i) {
            if (parts[i].empty() || parts[i] == ".") continue;
            if (parts[i] == "..") ++skip;
            else if (skip > 0) --skip;
            else names.push_back(parts[i]);
        }
        std::reverse(names.begin(), names.end());
        return "/" + join(names, "/");
    }
};
