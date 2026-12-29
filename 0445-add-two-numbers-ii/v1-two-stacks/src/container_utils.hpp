#pragma once

#include <utility>

// The standard containers split "look at the next element" and "remove it" into two calls.
// These helpers do both, for places where an expression needs the removed element.

/** Removes and returns the top of a std::stack or std::priority_queue. */
template <typename Container>
typename Container::value_type takeTop(Container& c) {
    typename Container::value_type value = c.top();
    c.pop();
    return value;
}

/** Removes and returns the first element of a std::queue or std::deque. */
template <typename Container>
typename Container::value_type takeFront(Container& c) {
    typename Container::value_type value = std::move(c.front());
    if constexpr (requires { c.pop_front(); }) {
        c.pop_front();
    } else {
        c.pop();
    }
    return value;
}

/** Removes and returns the last element of a std::vector or std::deque. */
template <typename Container>
typename Container::value_type takeBack(Container& c) {
    typename Container::value_type value = std::move(c.back());
    c.pop_back();
    return value;
}
