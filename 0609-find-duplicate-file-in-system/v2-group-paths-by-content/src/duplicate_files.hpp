#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "string_utils.hpp"

class DuplicateFiles {
public:
    std::vector<std::vector<std::string>> findDuplicate(const std::vector<std::string>& paths) {
        MyHashMap<std::string, std::vector<std::string>> byContent;
        for (const std::string& line : paths) {
            std::vector<std::string> parts = split(line, ' ');
            for (int i = 1; i < std::ssize(parts); ++i) {
                int open = static_cast<int>(parts[i].find('('));
                std::string content = parts[i].substr(open + 1, std::ssize(parts[i]) - open - 2);
                byContent[content].push_back(parts[0] + "/" + parts[i].substr(0, open));
            }
        }
        std::vector<std::vector<std::string>> groups;
        for (const std::vector<std::string>& files : byContent.values())
            if (std::ssize(files) > 1) groups.push_back(files);
        return groups;
    }
};
