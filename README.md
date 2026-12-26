# quickenv

Tiny zero-dependency CLI that loads a `.env` file and runs any command with those environment variables.

## Why

Most projects need environment variables. `quickenv` does one job: read a `.env` and run your command. No Python packages required beyond the standard library.

## Install

```bash
git clone https://github.com/Abdulci/quickenv.git
cd quickenv

# optional
chmod +x quickenv.py

# or just run with python
python3 quickenv.py --help

UsageBash# run a command with variables from .env
python3 quickenv.py python app.py

# use a different file
python3 quickenv.py -f .env.production ./server

# print export statements (for sourcing)
python3 quickenv.py --export
# then: eval $(python3 quickenv.py --export)

.env formatTekst# comments are ignored
DATABASE_URL=postgres://localhost/db
API_KEY="secret value"
DEBUG=1

LicenseMITTekst
4. Scroll down → green **Commit changes**.

After that, go to the main page of the repo and send a screenshot so I can check if the 5 files are clean.
