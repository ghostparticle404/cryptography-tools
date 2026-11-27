
# Python Virtual Environments: A Beginner's Guide

**Author:** GhostParticle404  
**Series:** Cryptography Tools — Troubleshooting  
**Level:** Beginner  
**Platforms:** macOS, Linux, Windows

## Table of Contents

1. [Introduction](#1-introduction)
2. [Understanding Python Environments](#2-understanding-python-environments)
3. [What Is a Virtual Environment?](#3-what-is-a-virtual-environment)
4. [The Externally Managed Environment Error](#4-the-externally-managed-environment-error)
5. [Checking Your Python Installation](#5-checking-your-python-installation)
6. [Creating a Virtual Environment](#6-creating-a-virtual-environment)
7. [Activating a Virtual Environment](#7-activating-a-virtual-environment)
8. [Installing Python Packages](#8-installing-python-packages)
9. [Verifying Your Environment](#9-verifying-your-environment)
10. [Running a Python Script](#10-running-a-python-script)
11. [Deactivating a Virtual Environment](#11-deactivating-a-virtual-environment)
12. [Reusing a Virtual Environment](#12-reusing-a-virtual-environment)
13. [Deleting and Recreating an Environment](#13-deleting-and-recreating-an-environment)
14. [Virtual Environments and GitHub](#14-virtual-environments-and-github)
15. [Common Errors and Solutions](#15-common-errors-and-solutions)
16. [Command Reference](#16-command-reference)
17. [Best Practices](#17-best-practices)
18. [Glossary](#18-glossary)
19. [References](#19-references)

---

## 1. Introduction

When working with Python, you will frequently need to
install external libraries, also known as packages
or dependencies.

However, installing packages directly into your system's
Python environment can create conflicts, compatibility
problems, and security concerns.

Python virtual environments provide a simple solution.

This guide explains what virtual environments are, why
they matter, and how to create and manage them.

It was inspired by an installation error encountered
while developing the RSA Breaker tool on macOS.

No previous experience with virtual environments
is required.

---

## 2. Understanding Python Environments

A Python environment consists of the Python interpreter
and the packages available to that interpreter.

When you install Python, you obtain an interpreter
capable of executing Python code.

Python also includes a standard library containing
many commonly used modules.

However, some projects require additional libraries.

Examples include:

| Package | Purpose |
|---|---|
| SymPy | Symbolic mathematics and number theory |
| NumPy | Numerical computation |
| pandas | Data analysis |
| requests | HTTP requests |
| pytest | Software testing |
| cryptography | Cryptographic operations |

These packages are not all included in a standard
Python installation.

They must be installed separately.

### What Is pip?

pip is Python's package installer.

It allows developers to download and install Python
packages from repositories such as the Python Package
Index (PyPI).

For example:

```bash
python -m pip install sympy
```

However, where the package is installed matters.

---

## 3. What Is a Virtual Environment?

A virtual environment is an isolated Python environment
created for a particular project.

It allows different projects to use different packages
and package versions without interfering with one another.

Imagine that you have three Python projects:

- A cryptography tool requiring SymPy.
- A data analysis project requiring pandas.
- A web application requiring Flask.

Instead of installing every dependency into a shared
system environment, each project can maintain its own
virtual environment.

```mermaid
flowchart TD
    A["Computer"] --> B["System Python"]
    A --> C["Cryptography Project"]
    A --> D["Data Analysis Project"]
    A --> E["Web Application"]
    C --> F["Virtual Environment"]
    D --> G["Virtual Environment"]
    E --> H["Virtual Environment"]
    F --> I["SymPy"]
    G --> J["pandas"]
    H --> K["Flask"]
```

Each environment maintains its own installed packages.

### Benefits

- Reduces dependency conflicts.
- Protects system-managed Python installations.
- Improves project reproducibility.
- Simplifies dependency management.
- Makes projects easier to share.
- Allows different projects to use different package versions.

### Is a Virtual Environment a Virtual Machine?

No.

A Python virtual environment isolates Python packages
and interpreter configuration.

It does not provide an independent operating system,
hardware virtualization, or a security sandbox.

| Feature | Virtual Environment | Virtual Machine |
|---|---|---|
| Isolates Python packages | Yes | Can do so |
| Independent operating system | No | Yes |
| Hardware virtualization | No | Typically |
| Lightweight | Yes | Comparatively heavier |
| Security sandbox | No | Provides stronger isolation, but not absolute security |

A virtual environment does not make untrusted Python
code safe to execute.

---

## 4. The Externally Managed Environment Error

Some Python installations are managed by operating
systems or package managers such as Homebrew.

Attempting to install packages globally may produce
the following error:

```text
error: externally-managed-environment
```

This error is associated with the protections
described in PEP 668.

Its purpose is to prevent Python package installations
from interfering with externally managed software.

### Why Does This Happen?

Your Python installation may be managed by:

- Homebrew on macOS.
- A Linux distribution's package manager.
- Another external software management system.

Installing packages globally could overwrite or
conflict with packages required by other applications.

### Recommended Solution

Create a virtual environment and install the required
packages inside that environment.

Do not bypass system protections simply to install
a project dependency.

Avoid using:

```bash
pip install sympy --break-system-packages
```

Although this option may bypass the restriction,
it can introduce conflicts in a managed environment.

---

## 5. Checking Your Python Installation

Open Terminal on macOS or Linux.

Run:

```bash
python3 --version
```

On Windows PowerShell:

```powershell
python --version
```

Example output:

```text
Python 3.12.0
```

Your installed version may be different.

If Python is not installed, visit:

https://www.python.org/downloads/

### Checking pip

On macOS or Linux:

```bash
python3 -m pip --version
```

On Windows:

```powershell
python -m pip --version
```

Using `python -m pip` helps ensure that pip belongs
to the Python interpreter you intend to use.

---

## 6. Creating a Virtual Environment

First, navigate to your project directory.

For example, if you downloaded Cryptography Tools
to your Desktop:

### macOS and Linux

```bash
cd ~/Desktop/cryptography-tools
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

### Windows PowerShell

Navigate to the appropriate project directory.

For example:

```powershell
cd "$HOME\Desktop\cryptography-tools"
```

Create the environment:

```powershell
python -m venv .venv
```

Adjust the directory path if your project is
stored elsewhere.

### Understanding the Command

| Component | Meaning |
|---|---|
| python3 | Runs the Python interpreter |
| -m | Executes a Python module |
| venv | Python's virtual environment module |
| .venv | Name of the environment directory |

The command creates a directory named `.venv`.

The leading dot makes the directory hidden by default
on macOS and many Linux file managers.

On macOS, press Command + Shift + . in Finder
to display hidden files.

### Example Project Structure

```text
cryptography-tools/
├── .venv/
├── .gitignore
├── README.md
├── rsa-breaker/
└── troubleshooting/
```

You generally create the environment only once
for each project.

---

## 7. Activating a Virtual Environment

Creating an environment does not automatically
activate it.

### macOS and Linux

```bash
source .venv/bin/activate
```

### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### Windows Command Prompt

```cmd
.venv\Scripts\activate.bat
```

After activation, your terminal prompt will
normally begin with:

```text
(.venv)
```

For example:

```text
(.venv) user@computer cryptography-tools %
```

Activation adjusts the terminal's PATH so that
commands such as `python` use the virtual
environment's interpreter.

Activation does not create a security boundary.

---

## 8. Installing Python Packages

With the environment activated, install the
required packages.

For example:

```bash
python -m pip install sympy
```

SymPy will be installed into the virtual
environment rather than the system environment.

### Installing from requirements.txt

Many Python projects include a requirements.txt file.

This file lists the external packages required
by the project.

The RSA Breaker requirements file contains:

```text
sympy
```

From the main cryptography-tools directory, run:

```bash
python -m pip install -r rsa-breaker/requirements.txt
```

The `-r` option instructs pip to read the
dependencies from the specified file.

### Listing Installed Packages

```bash
python -m pip list
```

### Viewing Package Information

```bash
python -m pip show sympy
```

### Recording Installed Package Versions

```bash
python -m pip freeze
```

This displays installed packages and their versions.

It can help document the environment used to
develop and test a project.

---

## 9. Verifying Your Environment

To confirm which Python interpreter is being used,
run:

```bash
python -c "import sys; print(sys.executable)"
```

The resulting path should point to the Python
interpreter inside your virtual environment.

Example on macOS:

```text
/Users/user/Desktop/cryptography-tools/.venv/bin/python
```

### Checking Whether SymPy Is Installed

```bash
python -c "import sympy; print(sympy.__version__)"
```

If a version number appears without an error,
SymPy is available to the current interpreter.

### Checking Environment Isolation

```bash
python -c "import sys; print(sys.prefix != sys.base_prefix)"
```

Expected output inside a standard virtual environment:

```text
True
```

---

## 10. Running a Python Script

Once the environment is activated and the
dependencies are installed, run your Python script.

For RSA Breaker:

```bash
python rsa-breaker/rsa_breaker.py
```

The program should display:

```text
============================================================
RSA BREAKER | GhostParticle404
============================================================

Enter RSA modulus (n):
```

Enter the following example:

```text
31243
```

The expected prime factors are:

```text
p = 157
q = 199
```

### Running Without Activation

Activation is convenient but not mandatory.

You can execute the virtual environment's Python
interpreter directly.

On macOS or Linux:

```bash
.venv/bin/python rsa-breaker/rsa_breaker.py
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe rsa-breaker/rsa_breaker.py
```

This can be useful when activation is unavailable
or when automating a task.

---

## 11. Deactivating a Virtual Environment

When you finish working, run:

```bash
deactivate
```

The `(.venv)` indicator should disappear from
your terminal prompt.

Deactivation does not:

- Delete the virtual environment.
- Uninstall its packages.
- Delete your Python scripts.
- Modify your project documentation.

It simply restores the terminal's previous
environment configuration.

---

## 12. Reusing a Virtual Environment

You do not need to recreate the environment or
reinstall its dependencies every time you work
on the project.

### macOS and Linux

```bash
cd ~/Desktop/cryptography-tools
source .venv/bin/activate
python rsa-breaker/rsa_breaker.py
```

### Windows PowerShell

```powershell
cd "$HOME\Desktop\cryptography-tools"
.\.venv\Scripts\Activate.ps1
python rsa-breaker/rsa_breaker.py
```

Adjust the directory path as necessary.

Closing your terminal normally ends the activated
session.

The virtual environment remains on your computer
until you delete it.

---

## 13. Deleting and Recreating an Environment

Virtual environments are generally disposable.

If an environment becomes corrupted or its
dependencies become incompatible, it can often
be recreated.

### Step 1: Deactivate the Environment

```bash
deactivate
```

Skip this step if the environment is not active.

### Step 2: Delete the Environment Directory

Locate the `.venv` folder inside your project.

Delete only that folder using your operating
system's file manager.

Do not delete your Python scripts, documentation,
or requirements.txt files.

### Step 3: Recreate the Environment

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 4: Reinstall Dependencies

```bash
python -m pip install -r rsa-breaker/requirements.txt
```

Your project should now have a fresh environment.

---

## 14. Virtual Environments and GitHub

Virtual environments should not normally be
uploaded to GitHub.

They may contain:

- Installed third-party packages.
- Platform-specific executable files.
- Cached files.
- Local filesystem references.
- Large numbers of unnecessary files.

Virtual environments are generally not portable
between computers.

Instead, publish the source code and a dependency
file that allows other users to recreate the
environment.

### Recommended .gitignore

```gitignore
# Python virtual environments
.venv/
venv/
env/

# Python cache files
__pycache__/
*.pyc
*.pyo

# macOS system files
.DS_Store

# Editor configuration
.vscode/
.idea/

# Environment variables
.env
```

### What Should Be Published?

| File or Directory | Publish to GitHub? |
|---|---|
| Python source files | Yes |
| README.md | Yes |
| requirements.txt | Yes |
| Documentation | Yes |
| .gitignore | Yes |
| .venv/ | No |
| __pycache__/ | No |
| .pyc files | No |
| .DS_Store | No |
| Files containing secrets | No |

### Manual GitHub Uploads

The .gitignore file affects normal Git tracking.

It does not automatically prevent files from
being uploaded through GitHub's website.

When uploading files manually, select only
the files and directories intended for publication.

---

## 15. Common Errors and Solutions

### Error 1: Externally Managed Environment

```text
error: externally-managed-environment
```

**Cause:** Attempting to install packages into
an externally managed Python environment.

**Solution:** Create and activate a virtual
environment before installing packages.

### Error 2: ModuleNotFoundError

```text
ModuleNotFoundError: No module named 'sympy'
```

**Cause:** SymPy is not installed in the Python
environment currently being used.

**Solution:**

Activate the correct environment and run:

```bash
python -m pip install sympy
```

### Error 3: Python Command Not Found

```text
python: command not found
```

**Possible causes:**

- Python is not installed.
- Python is not available through PATH.
- Your system uses the python3 command instead.

Try:

```bash
python3 --version
```

### Error 4: Activation File Not Found

```text
No such file or directory
```

**Possible causes:**

- You are in the wrong project directory.
- The virtual environment has not been created.
- The environment directory has a different name.

Confirm your location and verify that the
environment exists.

On macOS or Linux:

```bash
pwd
ls -la
```

### Error 5: PowerShell Execution Policy

Windows PowerShell may prevent activation scripts
from running.

Instead of changing system-wide execution policies,
you can run the virtual environment's interpreter
directly:

```powershell
.\.venv\Scripts\python.exe -m pip install sympy
```

Then execute your script:

```powershell
.\.venv\Scripts\python.exe rsa-breaker/rsa_breaker.py
```

### Error 6: Packages Installed but Not Found

You may have installed a package using a different
Python interpreter.

Check the active interpreter:

```bash
python -c "import sys; print(sys.executable)"
```

Check pip:

```bash
python -m pip --version
```

Using `python -m pip` rather than an independent
pip command helps avoid interpreter mismatches.

### Error 7: Python Code Pasted into the Terminal

You may encounter shell errors such as:

```text
zsh: event not found: /usr/bin/env
```

This can occur when Python source code is pasted
directly into the shell.

Python source code should normally be saved
in a file with the `.py` extension.

For example:

```text
rsa_breaker.py
```

Then execute the file using Python:

```bash
python rsa-breaker/rsa_breaker.py
```

The terminal shell and the Python interpreter
are different programs.

---

## 16. Command Reference

### macOS and Linux

| Task | Command |
|---|---|
| Check Python | `python3 --version` |
| Create environment | `python3 -m venv .venv` |
| Activate environment | `source .venv/bin/activate` |
| Install package | `python -m pip install sympy` |
| Install dependencies | `python -m pip install -r rsa-breaker/requirements.txt` |
| List packages | `python -m pip list` |
| Record package versions | `python -m pip freeze` |
| Run RSA Breaker | `python rsa-breaker/rsa_breaker.py` |
| Deactivate environment | `deactivate` |

### Windows PowerShell

| Task | Command |
|---|---|
| Check Python | `python --version` |
| Create environment | `python -m venv .venv` |
| Activate environment | `.\.venv\Scripts\Activate.ps1` |
| Install package | `python -m pip install sympy` |
| List packages | `python -m pip list` |
| Run RSA Breaker | `python rsa-breaker/rsa_breaker.py` |
| Deactivate environment | `deactivate` |

---

## 17. Best Practices

1. Create a separate virtual environment for each
   independent Python project.
2. Install packages inside the virtual environment.
3. Document project dependencies in requirements.txt.
4. Use python -m pip to avoid interpreter mismatches.
5. Exclude virtual environments from GitHub.
6. Avoid unnecessary system-wide package installations.
7. Obtain packages from trusted sources.
8. Review dependencies before installing them.
9. Keep Python and dependencies appropriately updated.
10. Never treat a virtual environment as a security sandbox.

A virtual environment improves dependency isolation
and project organization.

It does not prevent malicious Python code from
accessing files or other resources available to
your user account.

---

## 18. Glossary

| Term | Definition |
|---|---|
| Python interpreter | Program that executes Python code |
| Package | Installable collection of Python functionality |
| Dependency | External software required by a project |
| pip | Python package installer |
| PyPI | Python Package Index |
| venv | Python's built-in virtual environment module |
| Virtual environment | Isolated Python package environment |
| PATH | Environment variable used to locate executable programs |
| Activation | Configuring a shell to use a particular environment |
| requirements.txt | File describing project dependencies |
| .gitignore | File defining patterns Git should ignore |
| Homebrew | Package manager commonly used on macOS |
| PEP | Python Enhancement Proposal |
| PEP 668 | Specification for externally managed Python environments |

---

## 19. References

- Python Virtual Environment Documentation  
  https://docs.python.org/3/library/venv.html

- Python Packaging User Guide  
  https://packaging.python.org/

- PEP 668 — Externally Managed Environments  
  https://peps.python.org/pep-0668/

- pip Documentation  
  https://pip.pypa.io/en/stable/

- Python Package Index  
  https://pypi.org/

- SymPy Documentation  
  https://docs.sympy.org/

---

## Related Documentation

- [Cryptography Tools](../README.md)
- [RSA Breaker — Installation and User Guide](../rsa-breaker/README.md)
- [The Mathematics Behind RSA](../rsa-breaker/RSA_Mathematics.md)

---

**Author:** GhostParticle404

© 2026 GhostParticle404
