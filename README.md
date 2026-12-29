# Australian Weather Dashboard

## Overview
The Australian Weather Dashboard is a Python web application built with Flask that allows users to explore historical Australian weather data, view weather trends, and generate weather predictions.

The application follows the Model-View-Controller (MVC) design pattern to organize the project into separate components. This helps keep the code organized and makes it easier to maintain and expand.

Users can create an account, log in, and access the weather dashboard. Once logged in, users can upload weather datasets, explore temperature and rainfall patterns, and view weather prediction results.

## Features
### User Authentication
- User registration with first name, last name, email, and password.
- Passwords are hashed before being stored in the database.
- Login authentication using the registered email and password.
- Flask sessions maintain the user's login state.
- Dashboard access is restricted to authenticated users.
- Logout functionality clears the user's session.

### Weather Data
- Upload CSV files containing weather information.
- Load CSV files into Pandas DataFrames.
- Display the total number of records loaded.
- Explore temperature trends across Australian cities.
- View rainfall patterns.
- Calculate average temperatures.
- Categorize weather conditions based on temperature.
- Generate weather predictions using a machine learning model.

### Database
- SQLite database for storing user accounts.
- Unique email addresses for registered users.
- Parameterized SQL queries for database operations.

### Testing
- Pytest for automated testing.
- Tests for authentication page accessibility.
- Tests for dashboard session access.
- Tests for logout functionality.
- Tests for CSV record counts and column names.

## Technologies Used
| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application framework |
| Pandas | CSV processing and weather data analysis |
| SQLite | User account storage |
| HTML | Web page structure |
| CSS | Application styling |
| JavaScript | Frontend interactions and API requests |
| Scikit-learn | Weather prediction model |
| Pytest | Automated testing |

## MVC Design
The application uses the Model-View-Controller design pattern. Each component has a specific responsibility.
### Model
The Model handles the application's data and business logic.

Examples include:
- `user.py` defines the User class.
- `load_any_csv_to_df.py` handles loading CSV files into Pandas DataFrames.
- `weather_prediction.py` handles the weather prediction model.
- `my_module.py` contains supporting weather data functionality.

### View
The View handles what users see and interact with. The application uses HTML, CSS, and JavaScript to create the frontend.

Examples include:
- `login.html` displays the login page.
- `sign-up.html` displays the registration page.
- `index.html` displays the weather dashboard.

The CSS files handle page styling, while JavaScript handles frontend interactions and communication with Flask routes.

### Controller
The Controller handles incoming requests and connects the frontend with the application's models and other components.

Examples include:
- `pages.py` handles page navigation.
- `upload.py` handles CSV upload requests.
- `weather.py` handles weather-related API requests.
- `login_controller.py` handles user login.
- `sign_up_controller.py` handles account registration.
- `logout_controller.py` handles user logout.

### Additional Project Organization
The project also uses a repository and core database structure for user account operations.

- `core/database.py` creates SQLite database connections.
- `repositories/user_repository.py` handles database queries related to users.

This keeps database operations separate from the controllers.

## Installation
Install the required Python packages:

```bash
python3 -m pip install Flask pandas aiofiles scikit-learn pytest pytest-asyncio
```

### Database Setup
The application uses SQLite to store registered user accounts. The database is located in:

```bash
database/users.db
```

The user table uses the following structure:

```bash
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
);
```

## Running the Application
Once the dependencies are installed, navigate to the main project directory and run:

```bash
python3 app.py
```

Flask will start the local development server. Open the following address in your browser:

```bash
http://127.0.0.1:5000
```

The application will open on the login page.

### Application Routes
| Route | Method | Description |
|---|---|---|
| `/` | GET | Displays the login page |
| `/sign-up` | GET | Displays the registration page |
| `/sign-up` | POST | Creates a new user account |
| `/login` | GET | Displays the login page |
| `/login` | POST | Authenticates a user |
| `/dashboard` | GET | Displays the weather dashboard |
| `/logout` | POST | Logs out the current user |

Additional API routes are used for weather data, CSV uploads, and predictions.

## Security
### Password Hashing
Passwords are not stored as plain text in the database.
The application uses Werkzeug's `generate_password_hash()` function with the PBKDF2-SHA256 hashing method.
When a user logs in, `check_password_hash()` compares the submitted password against the stored password hash.

### Session Management
Flask sessions are used to keep track of authenticated users. After a successful login, the user's ID is stored in the session:

```bash
session['user_id'] = user_id
```

The dashboard checks whether a user ID exists in the session before allowing access. When a user logs out, the session is cleared:

```bash
session.clear()
```

### Database Security
Database queries use parameterized SQL statements rather than directly inserting user input into SQL queries. For example:

```bash
cursor.execute(
    "SELECT id, password FROM users WHERE email = ?",
    (email,)
)
```

This helps protect against SQL injection.

### Secret Key
Flask uses a secret key to sign session data.
The current application uses a locally configured secret key for development. Before deploying the application, this should be replaced with a strong secret stored in an environment variable.
The application should also be configured to use HTTPS and appropriate secure cookie settings before production deployment.

## Running Tests
The project uses Pytest to test application functionality. To run the test suite, execute:

```bash
python3 -m pytest
```

The current tests cover:

**Authentication Tests**
- Login page loads successfully.
- Registration page loads successfully.
- Dashboard redirects users who are not logged in.
- Dashboard loads for users with an authenticated session.
- Logout successfully clears the session.

**Weather Tests**
- CSV loader returns the expected number of records.
- CSV loader returns the expected column names.

The current test suite contains seven tests.

## Conclusion
The Australian Weather Dashboard combines web development, database management, data analysis, and machine learning into one application.

The project uses Flask and the MVC design pattern to organize its functionality while providing users with an interface for exploring Australian weather data.

Throughout development, the application was expanded to include user authentication, SQLite database integration, CSV processing, weather analysis, machine learning predictions, and automated testing.
