# COVID-19 Data Explorer: Academic Project Report

## Contents

1. [Introduction](#1-introduction)
2. [Software Design and Implementation](#2-software-design-and-implementation)
   - [2.1 Program Flow](#21-program-flow)
   - [2.2 Data Input and Processing](#22-data-input-and-processing)
   - [2.3 Database and CRUD Operations](#23-database-and-crud-operations)
   - [2.4 Web Interface with Streamlit](#24-web-interface-with-streamlit)
   - [2.5 Data Analysis and Visualisation](#25-data-analysis-and-visualisation)
   - [2.6 Security](#26-security)
3. [Reflection and Conclusion](#3-reflection-and-conclusion)
   - [3.1 What I Learned](#31-what-i-learned)
   - [3.2 Challenges](#32-challenges)
   - [3.3 Future Improvements](#33-future-improvements)
   - [3.4 Conclusion](#34-conclusion)
4. [Use of Generative AI](#4-use-of-generative-ai)
5. [References](#5-references)

## 1. Introduction

The COVID-19 Data Explorer is a Python and Streamlit application for viewing, analysing, and managing country-level COVID-19 case information. It is intended for users who need a straightforward interface for comparing countries and continents without directly handling a CSV or database. Users can register or log in, search and sort records, filter dashboard data, add or change rows, and ask a language model questions based on a summary of the loaded dataset.

The data is based on country-level information exposed by the disease.sh COVID-19 API. The application keeps a CSV snapshot at `DATA/raw.csv`, which contains each country's name, continent, and reported case count. This dataset is suitable for a data-management coursework application because it combines an external API, tabular processing, numeric and categorical analysis, and a clear set of CRUD operations. The checked-in snapshot also makes the application usable when the network or API is unavailable.

This report explains the application's structure and connected data flow, including data collection and cleaning, SQLite storage, authentication, Streamlit page behaviour, visualisation, AI integration, and security measures. The README in the repository provides installation instructions and operational guidance, whereas this report focuses on design decisions and implementation reasoning.

## 2. Software Design and Implementation

The project uses a small, modular architecture. `main.py` is the Streamlit entry point, `app_model/` contains reusable database, authentication, record, session, model, and AI logic, and `pages/` contains the separate interface screens. Scripts for downloading and loading data support setup outside the browser. This separation makes individual parts easier to test and avoids placing SQL and API logic directly inside the presentation pages.

### 2.1 Program Flow

```text
main.py (Home)
├── init_session() ─────────────── remember login state
├── connect_database() ─────────── open DATA/app.db
├── create_user_table() ────────── ensure users table exists
├── first-run check ───────────── load DATA/raw.csv into records
└── register or login
    └── st.session_state ───────── logged_in, username, role

Logged-in user
├── pages/1_Data.py
│   └── select column → search_records() → sort → dataframe
├── pages/2_Dashboard.py
│   └── read records → filter → CovidDataset → metrics/charts
├── pages/3_Manage.py
│   └── add/edit/delete helpers → SQLite records table
└── pages/4_Ask_AI.py
    └── summary + chat history → Groq/OpenAI client → response

External setup
fetch_data.py ── disease.sh API ── clean ── DATA/raw.csv
load_data.py ─── CSV ── SQLite records table + user migration
```

A request begins when the user opens `main.py`. Streamlit initializes the session and creates or opens `DATA/app.db`. It also creates the `users` table and, if there is no `records` table, imports `DATA/raw.csv`. The Home page calls `register_user()` or `login_user()`, and a successful login stores the username and role in `st.session_state`.

Each protected page begins by calling `require_login()`. If the session is logged out, the page warns the user and stops. Logged-in pages then use functions from `app_model/` to read or modify the same database. For example, the Data page calls `get_all_records()` and `search_records()`, while the Management page sends values to `add_record()`, `update_record()`, or `delete_record()`. Keeping these operations in named functions gives both the UI and tests one consistent implementation.

### 2.2 Data Input and Processing

`fetch_data.py` requests the disease.sh countries endpoint with `requests`, checks HTTP failures, and converts the JSON response to a pandas DataFrame with `json_normalize()`. The script renames API fields to `Country`, `Continent`, and `Cases`, retains only these useful fields, and removes rows where the country value is missing. `save_data()` writes the cleaned table to `DATA/raw.csv`. Errors from network access or HTTP status codes are caught and reported rather than allowed to crash the script.

The CSV is loaded in two ways. `load_data.py` is the explicit refresh command and replaces the SQLite `records` table with the CSV contents. On the first Streamlit run, `main.py` performs the same import through `load_csv()` when the records table does not yet exist. The data has little empty or invalid information: `tidy_data()` currently removes records with no country name, but no continent or case values are coerced or discarded. This is a reasonable boundary for the CSV snapshot, although a future version could validate negative case counts and convert malformed numeric values to an explicit missing-value state.

The model module also converts each pandas row into a `CountryRecord`. `CovidDataset` combines these objects and calculates country count, total cases, average cases, and the highest-case country. This demonstrates object-oriented structure, although the dashboard could use pandas calculations directly; keeping the calculations in class methods provides reuse and focused unit tests.

### 2.3 Database and CRUD Operations

The SQLite database is stored at `DATA/app.db`. `connect_database()` ensures the directory exists and returns a connection. The schema creates `users` with a primary key, a case-insensitive unique username, a password hash, and a role. The records table is generated from `DATA/raw.csv`, so its columns are driven by the data rather than declared manually.

| Table | Purpose | Key columns |
|---|---|---|
| `users` | Stores account credentials and roles | `id` (PK), `username` (UNIQUE), `password_hash`, `role` |
| `records` | Stores the country-level dataset | `Country`, `Continent`, `Cases`; SQLite `rowid` identifies a row |

Create operations are `add_user()` and `add_record()`. Read operations include `get_user()`, `get_all_users()`, `get_all_records()`, `count_records()`, and text search. Update operations change a user's role or one selected value in a record. Delete operations remove a named user or a record identified by `rowid`. `load_csv()` replaces the whole records table when a fresh CSV is loaded.

SQL placeholders are used for values. For example, the update helper executes `UPDATE records SET column = ? WHERE rowid = ?` with the values passed separately. This prevents user-entered strings from being interpreted as SQL. Column names cannot use placeholders, so `records.py` checks a selected column against `get_columns()` before building SQL. This avoids both SQL injection and accidental changes to unknown columns.

### 2.4 Web Interface with Streamlit

Streamlit reruns the page script after interactions such as form submissions or sidebar changes. The application therefore uses small session values to preserve authentication and chat history across reruns. `init_session()` creates `logged_in`, `username`, and `role` if they do not exist. `log_in()` sets them after successful verification, and `log_out()` clears them.

The Home page presents login and registration forms. The data, dashboard, management, and AI pages call `require_login()` at the top. This is a useful demonstration-level access boundary, not a complete server-side authorization system. Streamlit's session state also means the UI has to be designed around reruns: database connections are opened only while needed, and values are read again after each interaction.

The multipage interface keeps responsibilities clear. `1_Data.py` supports filtering and sorting, `2_Dashboard.py` calculates metrics and charts, `3_Manage.py` performs CRUD forms, and `4_Ask_AI.py` presents a chat interface. Streamlit's auto-generated navigation sidebar exposes these pages in the repository order.

### 2.5 Data Analysis and Visualisation

The dashboard provides three headline metrics: country count, average cases, and the country with the highest displayed case count. It also creates a bar chart of row counts by a selected category, a bar chart of average numeric values grouped by category, and a line chart showing every displayed numeric value in table order. The country and continent filters let a user narrow the dataset before aggregation. In the included COVID-19 dataset, these charts can reveal which continents dominate the view and how case totals vary across countries.

![Dashboard bar chart: average cases grouped by continent](docs/dashboard-chart.png)

*Figure 1: Dashboard category and summary charts. The exact chart view varies with selected continent filters and the refreshed dataset.*

### 2.6 Security

Passwords are stored using bcrypt. Registration generates a random bcrypt salt and produces a password hash with `bcrypt.hashpw()`. The salt is stored as part of the encoded hash, so separate registrations of the same password produce different hashes. Login calls `bcrypt.checkpw()` with the entered password and stored hash. It returns a generic login failure when the username or password is wrong, preventing the interface from revealing whether an account exists.

SQL injection occurs when untrusted text changes the structure of a query. Parameter placeholders such as `?` separate data from SQL syntax and ensure that login names, search text, and update values are handled as values. Record column names are separately validated against the actual table schema because SQLite placeholders do not work for identifiers.

API credentials are kept out of source code. The AI page checks `AI_API_KEY` in the environment and Streamlit secrets; the repository provides a `.streamlit/secrets.toml.example` placeholder and `.gitignore` excludes real secrets. The key should never be committed. The AI helper also sends a compact summary rather than the full table and instructs the model to answer only from that summary.

## 3. Reflection and Conclusion

### 3.1 What I Learned

The most valuable skill was tracing a web application as a connected pipeline rather than as isolated files. I learned how Streamlit reruns a script, how session state preserves login and chat data, and how a page can call shared database functions. I also gained practical experience with pandas and SQLite: pandas loaded and transformed the API data, while SQLite transactions stored users and records. Finally, designing the AI helper around summaries taught me how a prompt can limit context sent to an external provider.

### 3.2 Challenges

One challenge was preventing column names supplied by the interface from becoming SQL injection paths or invalid identifiers. The solution was to retrieve real column names and reject any name not in that list before placing it in a query. Text values can still be parameterised, but table and column identifiers require separate validation.

A second challenge was keeping the app usable before the database was populated. `main.py` now imports the included CSV if the records table is missing, while the Data and Dashboard pages report a clear setup message if the database is empty. This avoids one page failing simply because setup commands have not been run. Testing with temporary SQLite files also made database behaviour repeatable and independent of the user's local state.

### 3.3 Future Improvements

The data loader should validate numeric values more strongly and handle missing continent values consistently. This would prevent malformed API or CSV data from causing dashboard errors. A proper role-based authorization model could also restrict record management to particular roles; current `role` data exists but is not used to enforce page permissions.

The application could support database migrations and record-level ownership rather than a shared list of records. Finally, AI responses could cite the exact aggregation or rows used, and the provider settings could be moved into configuration so model names can change without editing Python code.

### 3.4 Conclusion

The project is a working Streamlit application that combines external data acquisition, pandas processing, SQLite CRUD, bcrypt authentication, interactive charts, and an optional AI assistant. It follows the original coursework plan and demonstrates how separate Python modules can form a complete user-facing data application. The key outcome is that a simple dataset can remain maintainable when input, storage, security, presentation, and analysis are divided into clear responsibilities.

## 4. Use of Generative AI

GitHub Copilot was used to inspect the repository and produce this README/report documentation draft by summarising the existing implementation. It was not used to replace or obscure the submitted application code. I can explain the repository code, data flow, database operations, authentication behaviour, and tests described here.

## 5. References

- disease.sh. “COVID-19 API.” https://disease.sh/
- Streamlit. “Streamlit documentation.” https://docs.streamlit.io/
- pandas. “pandas documentation.” https://pandas.pydata.org/docs/
- SQLite. “SQLite documentation.” https://www.sqlite.org/docs.html
- bcrypt. “bcrypt package documentation.” https://pypi.org/project/bcrypt/
- OpenAI. “OpenAI Python library.” https://github.com/openai/openai-python
