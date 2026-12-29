#pragma once

#include <string>
#include <vector>

#include "my_hash_set.hpp"

class DestinationCity {
public:
    std::string destCity(const std::vector<std::vector<std::string>>& paths) {
        MyHashSet<std::string> starts;
        for (const std::vector<std::string>& path : paths) starts.insert(path[0]);
        for (const std::vector<std::string>& path : paths)
            if (!starts.contains(path[1])) return path[1];
        return "";
    }
};
