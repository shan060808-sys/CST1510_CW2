# COVID-19 Data Explorer

A Streamlit application for exploring country-level COVID-19 case data. Users can register and sign in, search and chart the dataset, manage records, and ask an AI assistant questions about a summary of the data.

- **User guide:** This README
- **Academic report:** [REPORT.md](REPORT.md)

## Features

- **User accounts:** Registration and login with bcrypt-hashed passwords.
- **COVID-19 data:** Fetches country, continent, and case-count data from the [disease.sh API](https://disease.sh/); a CSV snapshot is included in the repository.
- **Data explorer:** Search records by column, sort results, and view the data in a table.
- **Dashboard:** Filter and group data, and view summary metrics and charts.
- **Record management:** Add, edit, and delete rows in the shared dataset.
- **Ask AI:** Ask questions about a compact dataset summary using Groq by default. This page requires an API key.
- **SQLite storage:** Stores user accounts and the application's records locally.

## Tech stack

| Area | Technology |
|---|---|
| Language | Python 3.10+ |
| Web app | Streamlit |
| Data processing | pandas |
| Database | SQLite (`sqlite3`) |
| Password hashing | bcrypt |
| Data source | disease.sh COVID-19 API |
| AI client | OpenAI-compatible Python client, configured for Groq |
| Tests | pytest |

## Getting started

### Requirements

- Python 3.10 or newer
- Git
- An internet connection to refresh the data or use the AI page

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/shan060808-sys/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Prepare the data

The repository includes `DATA/raw.csv`. On its first run, `main.py` creates the database and imports this CSV if the `records` table does not exist.

To retrieve a fresh CSV from disease.sh and load it into SQLite, run:

```bash
python fetch_data.py
python load_data.py
```

`load_data.py` replaces the existing `records` table with the rows in `DATA/raw.csv`. Run it again whenever you want to reload that CSV.

## Start the app

```bash
streamlit run main.py
```

Open the local URL shown in the terminal, then register an account or sign in. The **Data**, **Dashboard**, **Manage**, and **Ask AI** pages require login. The app's SQLite database is created at `DATA/app.db`.

## Ask AI configuration

The Ask AI page is optional; the rest of the app can be used without an AI key. Choose an environment variable or Streamlit secret:

```bash
# macOS / Linux
export AI_API_KEY="your-groq-api-key"

# Windows PowerShell
$env:AI_API_KEY="your-groq-api-key"
```

For a secrets file, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`, then add:

```toml
AI_API_KEY = "your-groq-api-key"
```

The provider is Groq by default, configured in `app_model/ai.py`. Never commit `.streamlit/secrets.toml` or share the key. For Streamlit Community Cloud, add the same `AI_API_KEY` setting in the app's **Settings → Secrets**.

The page sends a compact data summary, chat history, and the submitted question to the provider. Do not use the feature with data you are not authorized to share externally.

## Data and privacy notes

The source endpoint provides country-level COVID-19 data. `fetch_data.py` retains the country, continent, and case-count fields. The checked-in CSV is a snapshot and may become outdated; refresh it with `python fetch_data.py` when the API is available.

All signed-in users work with the same SQLite records. This coursework app demonstrates local authentication and data management rather than production identity controls or durable multi-user storage. SQLite persistence can differ on hosting platforms with ephemeral storage.

## Tests

Run the test suite from the repository root:

```bash
python -m pytest -v
```

The tests cover registration and login, password hashing, record CRUD and search, AI request behaviour with a mocked client, and the COVID-19 data model.

## Project structure

```text
CST1510_CW2/
├── app_model/              # Database, users, records, session, models, and AI
├── pages/
│   ├── 1_Data.py           # Searchable and sortable data table
│   ├── 2_Dashboard.py      # Filters, metrics, and charts
│   ├── 3_Manage.py         # Add, edit, and delete records
│   └── 4_Ask_AI.py         # AI chat page
├── DATA/
│   └── raw.csv             # Included country-level data snapshot
├── extras/                 # Coursework lab notebooks
├── tests/
│   └── test_project.py
├── .streamlit/
│   └── secrets.toml.example
├── fetch_data.py           # Fetch and clean disease.sh data
├── load_data.py            # Load CSV data and migrate legacy users
├── main.py                 # Streamlit entry point and authentication
├── auth.py                 # Earlier terminal authentication exercise
├── README.md               # Installation and usage guide
├── REPORT.md               # Academic design and implementation report
└── requirements.txt
```

## Deployment

The app can be deployed through [Streamlit Community Cloud](https://share.streamlit.io/): connect this repository, select `main.py` as the app file, and configure `AI_API_KEY` in the app's Secrets settings if you want to enable Ask AI. Consider the hosting platform's storage behavior before relying on SQLite for persistent records.

## Troubleshooting

- **Data page says the database has no data:** run `python load_data.py` from the repository root.
- **API refresh fails:** check internet access or whether `https://disease.sh/v3/covid-19/countries` is reachable.
- **Ask AI has no key:** set `AI_API_KEY` or add it to `.streamlit/secrets.toml`, then restart Streamlit.
- **Login is rejected:** ensure the username and password are correct; registration requires at least eight password characters.

## Acknowledgements

- COVID-19 country data: [disease.sh](https://disease.sh/)
- Application and test libraries: [Streamlit](https://docs.streamlit.io/), [pandas](https://pandas.pydata.org/), [bcrypt](https://pypi.org/project/bcrypt/), [OpenAI Python library](https://github.com/openai/openai-python), and [pytest](https://docs.pytest.org/)
