# BOOKWORM Backend

This project is the backend for the BOOKWORM application, which provides a platform for reading light novels and web novel translations online. The backend is built using Flask and SQLAlchemy to handle data storage and retrieval.

## Project Structure

```
bookworm-backend
├── src
│   ├── app.py               # Main entry point of the application
│   ├── db                   # Database module
│   │   ├── __init__.py      # Initializes the database module
│   │   └── models.py        # SQLAlchemy models for the database
│   ├── routes               # Route handlers for the application
│   │   └── __init__.py      # Sets up the routes
│   └── utils                # Utility functions
│       └── __init__.py      # Initializes the utils module
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd bookworm-backend
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application:**
   ```bash
   python src/app.py
   ```

## Usage

- The backend provides various endpoints for interacting with the database, including:
  - Fetching novels
  - User authentication
  - Updating chapters

Refer to the API documentation for detailed information on available endpoints and their usage.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.