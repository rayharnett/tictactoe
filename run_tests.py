import pytest
import sys
import time

def run_tests():
    print("=" * 60)
    print("🚀  Starting Test Runner...")
    print("=" * 60)
    print("Running tests in 'tests/' directory...\n")

    start_time = time.time()
    
    # Run pytest and capture the exit code
    # -v: verbose output
    exit_code = pytest.main(["-v", "tests"])
    
    end_time = time.time()
    duration = end_time - start_time

    print("\n" + "=" * 60)
    if exit_code == 0:
        print(f"✅  All tests passed successfully in {duration:.2f} seconds!")
    elif exit_code == 5:
        print("⚠️  No tests were found. Please check your 'tests/' directory.")
    else:
        print(f"❌  Tests failed with exit code: {exit_code}")
    print("=" * 60)
    
    return exit_code

if __name__ == "__main__":
    sys.exit(run_tests())
