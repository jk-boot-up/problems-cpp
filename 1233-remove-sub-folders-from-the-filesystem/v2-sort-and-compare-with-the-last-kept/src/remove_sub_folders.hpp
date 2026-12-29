#pragma once

#include <algorithm>
#include <string>
#include <vector>

class RemoveSubFolders {
public:
    std::vector<std::string> removeSubfolders(const std::vector<std::string>& folder) {
        std::vector<std::string> sorted = folder;
        std::sort(sorted.begin(), sorted.end());
        std::vector<std::string> out;
        for (const std::string& f : sorted)
            if (out.empty() || !f.starts_with(out.back() + "/")) out.push_back(f);
        return out;
    }
};
