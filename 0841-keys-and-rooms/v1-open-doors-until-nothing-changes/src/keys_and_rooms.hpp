#pragma once

#include <iterator>
#include <vector>

class KeysAndRooms {
public:
    bool canVisitAllRooms(const std::vector<std::vector<int>>& rooms) {
        std::vector<bool> open(rooms.size());
        open[0] = true;
        int count = 1, before = 0;
        while (count > before) {
            before = count;
            for (int room = 0; room < std::ssize(open); ++room) {
                if (!open[room]) continue;
                for (int key : rooms[room]) {
                    if (!open[key]) ++count;
                    open[key] = true;
                }
            }
        }
        return count == std::ssize(open);
    }
};
