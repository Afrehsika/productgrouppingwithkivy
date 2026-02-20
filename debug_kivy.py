import sys
import os

print(f"Python Executable: {sys.executable}")
print(f"Python Version: {sys.version}")
print(f"Current Working Directory: {os.getcwd()}")
print("sys.path:")
for p in sys.path:
    print(f"  {p}")

try:
    import kivy
    print(f"Kivy Imported Successfully: {kivy.__file__}")
    print(f"Kivy Version: {kivy.__version__}")
except ImportError as e:
    print(f"Failed to import kivy: {e}")
except Exception as e:
    print(f"An error occurred: {e}")
