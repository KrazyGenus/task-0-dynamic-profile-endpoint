

# A Simple REST API: Task 0

A Python project built with **FastAPI**, powered by **Uvicorn**, and managed with [`uv`](https://github.com/astral-sh/uv) for easy environment and dependency setup.

## Table of Contents

* [Introduction](#introduction)
* [Endpoint](#endpoint)
* [Tech Stack](#tech-stack)
* [Prerequisites](#prerequisites)
* [Installation](#installation)
* [Usage](#usage)
* [Testing](#testing)
* [License](#license)

## Introduction

This project implements a simple RESTful API endpoint that returns user profile information along with a dynamic cat fact fetched from an external API.

It demonstrates:

* Using **FastAPI** to create high-performance APIs.
* Consuming third-party APIs.
* Returning dynamic JSON responses.
* Managing dependencies and environments with **`uv`**, a modern Python project manager.

## Endpoint

| Method | Route | Description                                        |
| ------ | ----- | -------------------------------------------------- |
| `GET`  | `/me` | Returns profile information and a random cat fact. |

Example response:

```json
{
    "status": "success",
    "user": {
        "email": "bugfix.exe@gmail.com",
        "name": "Muhammad Hasim",
        "stack": "Python/FastAPI",
        },
    "timestamp": "<current UTC time in ISO 8601 format>",
    "fact": "<random cat fact from Cat Facts API>",
}
```

## Tech Stack

* **FastAPI** — Web framework
* **Uvicorn** — ASGI server
* **uv** — Dependency and environment management
* **Python 3.8+**

## Prerequisites

Make sure you have:

* Python 3.8 or higher
* `uv` installed globally:

  ```bash
  pip install uv
  ```

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/KrazyGenus/task-0-dynamic-profile-endpoint.git
   cd task-0-dynamic-profile-endpoint
   ```

2. Set up the environment and install dependencies:

   ```bash
   uv sync
   ```

3. (Optional) Activate the virtual environment:

   ```bash
   source .venv/bin/activate
   ```

   *(For Windows: `.venv\Scripts\activate`)*

## Usage

Start the FastAPI app with **Uvicorn**:

```bash
uv run uvicorn main:app --reload
```

Then open your browser at:

```
http://127.0.0.1:8000/me
```

Or test it from the command line:

```bash
curl http://127.0.0.1:8000/me
```

You can also view the auto-generated documentation:

* Swagger UI → [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Testing

Run tests inside the `uv` environment:

```bash
uv run pytest
```

## License

This project is licensed under the [MIT License](LICENSE).
