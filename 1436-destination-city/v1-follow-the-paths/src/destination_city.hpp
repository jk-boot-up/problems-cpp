#pragma once

#include <iterator>
#include <string>
#include <vector>

class DestinationCity {
public:
    std::string destCity(const std::vector<std::vector<std::string>>& paths) {
        std::string city = paths[0][1];
        for (int i = 0; i < std::ssize(paths); ++i) {
            if (paths[i][0] != city) continue;
            city = paths[i][1];
            i = -1;  // search again from the beginning
        }
        return city;
    }
};
