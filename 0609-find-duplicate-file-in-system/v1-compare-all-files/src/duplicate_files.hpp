#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class DuplicateFiles {
public:
    std::vector<std::vector<std::string>> findDuplicate(const std::vector<std::string>& paths) {
        std::vector<std::vector<std::string>> files;  // path and content
        for (const std::string& line : paths) {
            std::vector<std::string> parts = split(line, ' ');
            for (int i = 1; i < std::ssize(parts); ++i) {
                int open = static_cast<int>(parts[i].find('('));
                files.push_back({parts[0] + "/" + parts[i].substr(0, open), parts[i].substr(open)});
            }
        }
        std::vector<bool> done(files.size());
        std::vector<std::vector<std::string>> groups;
        for (int i = 0; i < std::ssize(done); ++i) {
            if (done[i]) continue;
            std::vector<std::string> same = {files[i][0]};
            for (int j = i + 1; j < std::ssize(done); ++j) {
                if (files[i][1] != files[j][1]) continue;
                same.push_back(files[j][0]);
                done[j] = true;
            }
            if (std::ssize(same) > 1) groups.push_back(same);
        }
        return groups;
    }
};
