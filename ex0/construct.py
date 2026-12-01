import sys
import os
import site


def check_virtual_environment() -> bool:
    return sys.prefix != sys.base_prefix


def get_environment_name() -> str | None:
    if check_virtual_environment():
        return os.path.basename(sys.prefix)
    return None


def display_status() -> None:
    if check_virtual_environment():
        print("MATRIX STATUS: Welcome to the construct")
    else:
        print("MATRIX STATUS: You're still plugged in")

    print(f"Current Python: {sys.executable}")

    env_name = get_environment_name()

    if env_name:
        print(f"Virtual Environment: {env_name}")
        print(f"Environment Path: {sys.prefix}")
        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting"
              " the global system.")
        print("Package installation path:")
        print(site.getsitepackages()[0])
    else:
        print("Virtual Environment: None detected")
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print("To enter the construct, run:")
        print("python3 -m virtualenv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows")
        print("Then run this program again.")


if __name__ == "__main__":
    display_status()
