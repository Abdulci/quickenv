# quickenv

Tiny zero-dependency CLI that loads a `.env` file and runs any command with those environment variables.

## Why

Most projects need environment variables. `quickenv` does one job: read a `.env` and run your command. No Python packages required beyond the standard library.

## Install

```bash
# clone
git clone https://github.com/YOUR_USERNAME/quickenv.git
cd quickenv

# make it executable (optional)
chmod +x quickenv.py

# or just run with python
python3 quickenv.py --help
