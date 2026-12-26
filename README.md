# quickenv

Tiny zero-dependency CLI that loads a `.env` file and runs any command with those environment variables.

## Why

Most projects need environment variables. `quickenv` does one job: read a `.env` and run your command. No Python packages required beyond the standard library.

## Install

```bash
git clone https://github.com/Abdulc1/quickenv.git
cd quickenv

# optional
chmod +x quickenv.py

# or just run with python
python3 quickenv.py --help
```

## Usage

```bash
# run a command with variables from .env
python3 quickenv.py python app.py

# use a different file
python3 quickenv.py -f .env.production ./server

# print export statements (for sourcing)
python3 quickenv.py --export
# then: eval $(python3 quickenv.py --export)
```

## .env format

```text
# comments are ignored
DATABASE_URL=postgres://localhost/db
API_KEY="secret value"
DEBUG=1
```

## License

MIT

4. Scroll down -> click green **Commit changes**

That's the complete correct README. After you commit it, go to the main page of the repo and send a screenshot.
