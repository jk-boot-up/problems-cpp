# How to run: 535. Encode and Decode TinyURL

**Version:** v1, Random codes

This folder is a complete project of its own. Follow the steps from top to bottom; steps 5 to 8 are optional.

## Step 1: Check the tools

You need a C++ compiler with C++20 support (GCC 11, Clang 14 or newer) and `make`. Nothing else has to be installed.

* **macOS:** `xcode-select --install`
* **Ubuntu / Debian:** `sudo apt install g++ make`
* **Windows:** run `wsl --install` once, open Ubuntu, and continue there as on Ubuntu.

Check that both are available:

```bash
c++ --version
make --version
```

## Step 2: Open the project folder

Get the collection once, if you do not have it yet:

```bash
git clone https://github.com/jk-boot-up/problems-cpp.git
cd problems-cpp
```

From the main folder of the collection, go to this project:

```bash
cd 0535-encode-and-decode-tinyurl
cd v1-random-codes
```

## Step 3: Build and run the tests

```bash
make
```

The first run shows the compiler commands. After them, you should see:

```text
my_hash_map_test:
  PASSED  putGetOverwriteErase
  PASSED  survivesResizingAndCollisions
  PASSED  indexOperatorInsertsDefault
  PASSED  copyAndMove
  PASSED  hashSet
5 of 5 tests passed
tiny_url_codec_test:
  PASSED  examples
1 of 1 tests passed
```

`my_hash_map_test` tests the hash table that the solution uses; `tiny_url_codec_test` tests the solution itself.

## Step 4: Watch the animation

Open `animation/index.html` in a browser, by double click or with one of these commands:

```bash
open animation/index.html        # macOS
xdg-open animation/index.html    # Linux
explorer.exe animation           # Windows (WSL): opens the folder
```

Choose the **Walkthrough** tab, pick the scenario and press **Play**. It works offline. Space plays or pauses, the arrow keys go step by step, and N turns the voice on or off.

## Step 5: Try your own input

Open `tests/tiny_url_codec_test.cpp`, add a test with a new name and your own values, and run `make` again.

The first test of the file shows how it is done:

```cpp
TEST(examples) {
    const std::string url = "https://leetcode.com/problems/design-tinyurl";
    expectEqual(url, solution.decode(solution.encode(url)));
    std::vector<std::string> codes;
    for (int i = 0; i < 200; ++i) codes.push_back(solution.encode(url + "/" + std::to_string(i)));
    for (int i = 0; i < 200; ++i) expectEqual(url + "/" + std::to_string(i), solution.decode(codes[i]));
    expectEqual(200, std::ssize(asSet(codes)));
}
```

## Step 6: Look for memory errors

This runs the same tests with the address and undefined behaviour sanitizers:

```bash
make sanitize
```

On Linux, this also reports memory that is never freed. On macOS, the sanitizers do not check for that.

## Step 7: Build in another way

With CMake 3.20 or newer (`brew install cmake` or `sudo apt install cmake`):

```bash
cmake -B build
cmake --build build
ctest --test-dir build --output-on-failure
```

Or with the compiler alone:

```bash
mkdir -p build
c++ -std=c++20 -O2 tests/my_hash_map_test.cpp \
    -o build/my_hash_map_test
c++ -std=c++20 -O2 tests/tiny_url_codec_test.cpp \
    -o build/tiny_url_codec_test
./build/my_hash_map_test
./build/tiny_url_codec_test
```

## Step 8: Clean up

This removes the `build` folder:

```bash
make clean
```

## If something does not work

* **`c++: command not found` or `make: command not found`:** install the tools from step 1 and open a new terminal.
* **An error about `-std=c++20`, or `std::ssize` is unknown:** the compiler is too old. Name a newer one, for example `make clean` and then `make CXX=g++-13`.
* **`No rule to make target` or `No targets specified`:** the terminal is in the wrong folder. Go back to step 2.
* **A test says `FAILED`:** the line above it shows the file, the line, the expected and the actual value.
