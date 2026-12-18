# Python Data Automation Tool

## Project Overview

The Python Data Automation Tool automates fetching online data, saving structured information, and generating activity logs.

It uses the Requests library to retrieve data from the JSONPlaceholder API and Python file handling to save the results.

## Features

- Fetches data from an external REST API.
- Uses Requests to handle HTTP requests.
- Saves API responses in timestamped JSON files.
- Generates timestamped activity log files.
- Validates input data before generating logs.
- Uses modular functions for reusable code.
- Includes automated tests using pytest.

## Technologies Used

- Python 3
- pip
- Requests
- JSON
- Pytest
- JSONPlaceholder API

## Project Structure

```text
course-7-module-6-pip-pypi-scripting-lab/
├── lib/
│   ├── __init__.py
│   └── generate_log.py
├── testing/
│   ├── __init__.py
│   └── test_generate_log.py
├── generate_log.py
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd course-7-module-6-pip-pypi-scripting-lab
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the automation script:

```bash
python generate_log.py
```

The script retrieves a sample post from:

https://jsonplaceholder.typicode.com/posts/1

It then generates:

- A timestamped JSON file containing the API response.
- A timestamped text file containing activity logs.

## Running Tests

Run the automated tests:

```bash
pytest -v
```

## Managing Dependencies

To update the dependency list:

```bash
pip freeze > requirements.txt
```

## Learning Outcomes

This project demonstrates:

1. Installing and managing Python packages using pip.
2. Integrating external APIs using Requests.
3. Writing reusable Python functions.
4. Managing files using Python File I/O.
5. Generating timestamped output files.
6. Writing and running automated tests.
7. Managing dependencies using requirements.txt.

## Author

Evans

## License

See LICENSE.md for licensing information.