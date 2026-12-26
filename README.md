<div align="center">

# COVID-19 Data Explorer Application

**This project is a Python-based COVID-19 Data Explorer Application developed using Streamlit**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Demo Video](https://drive.google.com/file/d/1mZWhL_a_QwJdWmAwm3gBpdSnk6TPlEUh/view?usp=sharing) 

<img src="<img width="941" height="459" alt="image" src="https://github.com/user-attachments/assets/3b47b367-331e-4b2b-a89b-2699d93e13dc" />
" alt="Dashboard screenshot" width="800">

</div>



## 1. Project Overview

This project is a Python-based COVID-19 Data Explorer Application developed using Streamlit. It retrieves country-level COVID-19 information from an external API, processes and stores the data, and presents it through an interactive dashboard.

The application includes user registration and login, password security, database management, data visualisation and an AI-assisted question-answering feature.

## 2. Features

- **API Data Collection:** Retrieves COVID-19 data by country using the disease.sh API.
- **Data Processing:** Converts JSON responses into a Pandas DataFrame, selects relevant columns and saves the cleaned data as a CSV file.
- **User Authentication:** Allows users to register and log in using bcrypt password hashing.
- **SQLite Database:** Stores user accounts and COVID-19 records.
- **Data Page:** Displays records and supports searching and sorting.
- **Interactive Dashboard:** Displays summary statistics and charts, with filters for exploring the dataset.
- **Object-Oriented Programming:** Uses the `CountryRecord` and `CovidDataset` classes to represent country information and calculate dataset statistics.
- **Data Management:** Supports creating, reading, updating and deleting COVID-19 records.
- **AI Integration:** Allows users to ask questions about the dataset using an AI service.

## 3. Technologies Used

- Python
- Streamlit
- Pandas
- SQLite
- bcrypt
- Requests
- OpenAI API
- Pytest

## 4. Project Structure

```text
CST1510_CW2/
│
├── app_model/
│   ├── __init__.py
│   ├── ai.py
│   ├── db.py
│   ├── models.py
│   ├── records.py
│   ├── schema.py
│   ├── session.py
│   └── users.py
│
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
│
├── DATA/
│   └── raw.csv
│
├── tests/
│   └── test_project.py
│
├── extras/
│   ├── W08_Lab.ipynb
│   ├── W09_Lab.ipynb
│   ├── W10_Lab.ipynb
│   ├── W11_Lab.ipynb
│   └── W12_Lab.ipynb
│
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml.example
│
├── auth.py
├── fetch_data.py
├── load_data.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 5. Installation

### Requirements

- Python 3.10 or later
- Internet connection for retrieving API data
- Git (optional, for cloning the repository)

### Clone the repository

```bash
git clone https://github.com/shan060808-sys/CST1510_CW2.git
cd CST1510_CW2
```

### Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 6. Running the Application

Follow these steps from the main project directory.

### Step 1: Fetch COVID-19 data

```bash
python fetch_data.py
```

This retrieves the data from the API, processes it and saves it to `DATA/raw.csv`.

### Step 2: Load data into SQLite

```bash
python load_data.py
```

This initialises the database and loads the COVID-19 records.

### Step 3: Start the Streamlit application

```bash
streamlit run main.py
```

Open the local URL displayed in the terminal.

### Step 4: Register and log in

Create an account through the Register tab. After logging in, the protected application pages become available.

## 7. Object-Oriented Programming

The project includes two additional classes.

### CountryRecord

Represents an individual country and stores its country name, continent and number of COVID-19 cases.

### CovidDataset

Manages a collection of `CountryRecord` objects. It provides methods to count countries, calculate total and average cases, and identify the country with the highest number of cases.

These classes are used by the dashboard to organise country information and calculate summary statistics.

## 8. Database and Security

The application uses SQLite to store user accounts and COVID-19 records.

Passwords are not stored as plain text. The application uses bcrypt to generate salted password hashes and verify passwords during login.

Database operations use parameterised SQL queries to help protect against SQL injection. User input is also validated before records are added or modified.

Sensitive files, including local database files, user records and API keys, should not be committed to GitHub.

## 9. Testing

The project uses pytest to test important application functionality.

The tests cover:

- User registration and login.
- Password hashing and verification.
- Duplicate username handling.
- Database CRUD operations.
- Search validation.
- AI functionality using a mocked client.
- `CountryRecord` and `CovidDataset` classes.
- Empty dataset handling.
- Invalid and malformed input handling.

Run the tests from the project directory:

```bash
python -m pytest -v
```

## 10. AI Configuration

The Ask AI page requires an API key.

For local development, create `.streamlit/secrets.toml` and add:

```toml
AI_API_KEY = "your-api-key"
```

For Streamlit Community Cloud, add the same setting under the application's Secrets configuration.

Never commit real API keys or the `secrets.toml` file to GitHub.

The application can still be used without an AI key, although the Ask AI feature will be unavailable.

## 11. Deployment

The application can be deployed using Streamlit Community Cloud.

1. Push the project to GitHub.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect the GitHub repository.
4. Select the `main` branch.
5. Set the main file path to `main.py`.
6. Deploy the application.
7. Configure `AI_API_KEY` under the application's Secrets settings if the AI feature is required.

The SQLite database uses local application storage and is not a managed cloud database. Data persistence should therefore be considered when using the deployed application.

## 12. Author

**Project:** CST1510 Python Coursework 2 (CW2)

**Dataset:** COVID-19 country-level data

**Repository:** https://github.com/shan060808-sys/CST1510_CW2
