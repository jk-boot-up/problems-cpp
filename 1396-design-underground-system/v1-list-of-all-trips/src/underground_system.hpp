#pragma once

#include <iterator>
#include <string>
#include <vector>

class UndergroundSystem {
    struct Trip {
        int id = 0;
        int begin = 0;
        int end = -1;
        std::string from;
        std::string to;
    };

    std::vector<Trip*> trips;

public:
    void checkIn(int id, const std::string& stationName, int t) {
        Trip* trip = new Trip();
        trip->id = id;
        trip->from = stationName;
        trip->begin = t;
        trips.push_back(trip);
    }

    void checkOut(int id, const std::string& stationName, int t) {
        int i = std::ssize(trips) - 1;
        while (trips[i]->id != id) --i;
        trips[i]->to = stationName;
        trips[i]->end = t;
    }

    double getAverageTime(const std::string& startStation, const std::string& endStation) {
        long long total = 0, count = 0;
        for (Trip* trip : trips) {
            if (trip->end < 0 || trip->from != startStation || trip->to != endStation) continue;
            total += trip->end - trip->begin;
            ++count;
        }
        return static_cast<double>(total) / count;
    }
};
