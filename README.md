
# CitizenConnect App Security

CitizenConnect is a simple Python application for recording
and viewing citizen service requests.

## Features

- Submit a citizen service request
- View submitted requests
- Track request status

## Technology

- Python
- Git
- GitHub
- Visual Studio Code

## Run the application

```powershell
python app.py
```

## Website

Visit the [CitizenConnect landing page](https://shanconsult1987.github.io/citizenconnect/).
GitHub Pages publishes `index.html` from the root of the `main` branch.
The website introduces the project; submitting and viewing requests requires
running the Python application locally.

## Intentionally vulnerable training examples

These standalone scripts are not part of the application:

- `admin_tool.py` demonstrates shell command injection.
- `code_injection_demo.py` demonstrates Python code injection by passing
  user input directly to `exec`.

**Do not use these examples in production.** Run them only in a disposable,
isolated environment without credentials, sensitive data, or network access.
The code-injection example executes arbitrary Python with your current
permissions; the opt-in flag is an acknowledgement, not a sandbox.

Inside that isolated environment, explicitly enable the demonstration:

```shell
python code_injection_demo.py --unsafe-demo
```

For a harmless demonstration, enter `value = 6 * 7; print(value)`.
Never pass untrusted input to `exec` in real application code.

## Project structure

```text
CitizenConnect/
├── app.py
├── index.html
├── service.py
└── README.md
```

## Note

This training application stores data in memory.
Requests are cleared when the application exits.
