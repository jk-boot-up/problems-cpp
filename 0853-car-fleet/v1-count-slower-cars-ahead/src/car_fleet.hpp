#pragma once

#include <iterator>
#include <vector>

class CarFleet {
public:
    int carFleet(int target, const std::vector<int>& position, const std::vector<int>& speed) {
        int fleets = 0;
        for (int i = 0; i < std::ssize(position); ++i) {
            bool leads = true;
            for (int j = 0; j < std::ssize(position) && leads; ++j) {
                bool ahead = position[j] > position[i];
                bool slower = static_cast<long long>(target - position[j]) * speed[i] >=
                              static_cast<long long>(target - position[i]) * speed[j];
                if (ahead && slower) leads = false;
            }
            if (leads) ++fleets;
        }
        return fleets;
    }
};
