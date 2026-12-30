# How to run: 1335. Minimum Difficulty of a Job Schedule

**Version:** v3, DP with a monotonic stack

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
cd 1335-minimum-difficulty-of-a-job-schedule
cd v3-dp-with-a-monotonic-stack
```

## Step 3: Build and run the tests

```bash
make
```

The first run shows the compiler commands. After them, you should see:

```text
job_schedule_difficulty_test:
  PASSED  examples
1 of 1 tests passed
```

## Step 4: Watch the animation

Open `animation/index.html` in a browser, by double click or with one of these commands:

```bash
open animation/index.html        # macOS
xdg-open animation/index.html    # Linux
explorer.exe animation           # Windows (WSL): opens the folder
```

Choose the **Walkthrough** tab, pick one of the 2 scenarios and press **Play**. It works offline. Space plays or pauses, the arrow keys go step by step, and N turns the voice on or off.

## Step 5: Try your own input

Open `tests/job_schedule_difficulty_test.cpp`, add a test with a new name and your own values, and run `make` again.

The first test of the file shows how it is done:

```cpp
TEST(examples) {
    expectEqual(7, solution.minDifficulty({6, 5, 4, 3, 2, 1}, 2));
    expectEqual(-1, solution.minDifficulty({9, 9, 9}, 4));
    expectEqual(3, solution.minDifficulty({1, 1, 1}, 3));
    expectEqual(843, solution.minDifficulty({11, 111, 22, 222, 33, 333, 44, 444}, 6));
    expectEqual(15, solution.minDifficulty({7, 1, 7, 1, 7, 1}, 3));
    expectEqual(5, solution.minDifficulty({5}, 1));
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
c++ -std=c++20 -O2 tests/job_schedule_difficulty_test.cpp \
    -o build/job_schedule_difficulty_test
./build/job_schedule_difficulty_test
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
