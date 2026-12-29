#pragma once

#include <string>
#include <vector>

#include "my_hash_set.hpp"

class RemoveSubFolders {
public:
    std::vector<std::string> removeSubfolders(const std::vector<std::string>& folder) {
        MyHashSet<std::string> all;
        for (const std::string& f : folder) all.insert(f);
        std::vector<std::string> out;
        for (const std::string& f : folder) {
            bool inside = false;
            for (int i = static_cast<int>(f.rfind('/')); i > 0 && !inside; i = static_cast<int>(f.rfind('/', i - 1)))
                inside = all.contains(f.substr(0, i));
            if (!inside) out.push_back(f);
        }
        return out;
    }
};
