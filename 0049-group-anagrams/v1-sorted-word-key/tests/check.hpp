#pragma once

// A very small test framework, so that every project builds with nothing but a C++20 compiler.
//
//   TEST(name) { expectEqual(4, solution.add(2, 2)); }
//
// Every TEST registers itself; main() (at the end of this file) runs them all and reports each one.

#include <cmath>
#include <cstdint>
#include <exception>
#include <functional>
#include <iostream>
#include <optional>
#include <random>
#include <set>
#include <sstream>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>

namespace check_framework {

struct Test {
    std::string name;
    std::function<void()> run;
};

inline std::vector<Test>& tests() {
    static std::vector<Test> all;
    return all;
}

inline int failures = 0;

struct Registrar {
    Registrar(std::string name, std::function<void()> run) { tests().push_back({std::move(name), std::move(run)}); }
};

// Printing values in failure messages.
template <typename T>
void print(std::ostream& out, const T& value);

template <typename T>
void print(std::ostream& out, const std::vector<T>& values) {
    out << '[';
    for (std::size_t i = 0; i < values.size(); ++i) {
        if (i > 0) out << ", ";
        print(out, static_cast<const T&>(values[i]));
    }
    out << ']';
}

template <typename T>
void print(std::ostream& out, const std::set<T>& values) {
    print(out, std::vector<T>(values.begin(), values.end()));
}

template <typename T>
void print(std::ostream& out, const std::optional<T>& value) {
    if (value) {
        print(out, *value);
    } else {
        out << "null";
    }
}

template <typename T>
void print(std::ostream& out, const T& value) {
    if constexpr (std::is_same_v<T, bool>) {
        out << (value ? "true" : "false");
    } else if constexpr (std::is_convertible_v<T, std::string>) {
        out << '"' << value << '"';
    } else if constexpr (requires { out << value; }) {
        out << value;
    } else {
        out << "<value>";
    }
}

inline void fail(const std::string& message, const char* file, int line) {
    ++failures;
    std::cout << "    " << file << ':' << line << ": " << message << '\n';
}

inline int runAll() {
    int failedTests = 0;
    for (const Test& test : tests()) {
        const int before = failures;
        try {
            test.run();
        } catch (const std::exception& e) {
            fail(std::string("unexpected exception: ") + e.what(), test.name.c_str(), 0);
        }
        const bool passed = failures == before;
        if (!passed) ++failedTests;
        std::cout << (passed ? "  PASSED  " : "  FAILED  ") << test.name << '\n';
    }
    std::cout << tests().size() - static_cast<std::size_t>(failedTests) << " of " << tests().size()
              << " tests passed\n";
    return failedTests == 0 && !tests().empty() ? 0 : 1;
}

}  // namespace check_framework

// The expected type is taken from the actual value, so an expected list can be written as {1, 2, 3}.
template <typename T>
void expectEqual(const std::type_identity_t<T>& expected, const T& actual, const char* file = __builtin_FILE(),
                 int line = __builtin_LINE()) {
    if (expected == actual) return;
    std::ostringstream message;
    message << "expected ";
    check_framework::print(message, expected);
    message << " but got ";
    check_framework::print(message, actual);
    check_framework::fail(message.str(), file, line);
}

inline void expectNear(double expected, double actual, double tolerance, const char* file = __builtin_FILE(),
                       int line = __builtin_LINE()) {
    if (std::abs(expected - actual) <= tolerance) return;
    std::ostringstream message;
    message << "expected " << expected << " but got " << actual;
    check_framework::fail(message.str(), file, line);
}

inline void expectTrue(bool condition, const char* file = __builtin_FILE(), int line = __builtin_LINE()) {
    if (!condition) check_framework::fail("expected the condition to be true", file, line);
}

inline void expectFalse(bool condition, const char* file = __builtin_FILE(), int line = __builtin_LINE()) {
    if (condition) check_framework::fail("expected the condition to be false", file, line);
}

inline void expectNear(const std::vector<double>& expected, const std::vector<double>& actual, double tolerance,
                       const char* file = __builtin_FILE(), int line = __builtin_LINE()) {
    expectEqual(expected.size(), actual.size(), file, line);
    for (std::size_t i = 0; i < expected.size(); ++i) expectNear(expected[i], actual[i], tolerance, file, line);
}

template <typename Function>
void expectThrows(Function function, const char* file = __builtin_FILE(), int line = __builtin_LINE()) {
    try {
        function();
    } catch (const std::exception&) {
        return;
    }
    check_framework::fail("expected an exception", file, line);
}

/** Lets a temporary be passed to a function that changes its argument in place. */
template <typename T>
T& lvalue(T&& value) {
    return value;
}

/** The distinct elements in sorted order, for results that may come in any order. */
template <typename T>
std::set<T> asSet(const std::vector<T>& values) {
    return std::set<T>(values.begin(), values.end());
}

/** Repeatable random numbers for randomized tests: the same seed always gives the same test data. */
class Random {
public:
    explicit Random(unsigned seed) : engine_(seed) {}

    int nextInt(int bound) { return nextInt(0, bound); }
    int nextInt(int from, int to) { return from + static_cast<int>(engine_() % static_cast<std::uint32_t>(to - from)); }
    bool nextBoolean() { return (engine_() & 1u) != 0; }

private:
    std::mt19937 engine_;
};

#define TEST(name)                                                 \
    static void test_##name();                                     \
    static const check_framework::Registrar register_##name(#name, test_##name); \
    static void test_##name()

int main() { return check_framework::runAll(); }
