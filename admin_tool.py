
# admin_tool.py

import subprocess


def check_service(service_name):
    """
    Demonstration of unsafe command execution.
    This example is intentionally insecure.
    Do not use in production.
    """

    command = "echo Checking service " + service_name

    subprocess.run(
        command,
        shell=True,
        check=False
    )


if __name__ == "__main__":
    name = input("Enter service name: ")
    check_service(name)
