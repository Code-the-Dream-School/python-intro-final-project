<!-- TITLE: the project name, with 1-2 sentences about what it does -->
# Country Lookup CLI

A command-line program that fetches data about every country from the REST Countries API
and lets you type a country name to see its capital, region and population.

<!-- API SECTION: names the API I used (the assignment requires this) -->
## API

This project uses the [REST Countries](https://restcountries.com) API.
It needs a free API key, which the program reads from an environment variable named
`RESTCOUNTRIES_API_KEY`. The key is not stored in the code.

<!-- INSTALLATION: the steps for a stranger to get my project running -->
## Installation

Step 1. Clone this repository:

    git clone https://github.com/ArachellyCan/python-intro-final-project.git
    cd python-intro-final-project

Step 2. Create and activate a virtual environment (Windows, Git Bash):

    python -m venv .venv
    source .venv/Scripts/activate

Step 3. Install dependencies:

    pip install -r requirements.txt

Step 4. Set your API key for this terminal window:

    export RESTCOUNTRIES_API_KEY="your-key-here"

<!-- USAGE: how to start the program and what happens when it runs -->
## Usage

    python main.py

The program downloads every country from the API, then asks "Enter a country name:".
Type a name and press Enter to see that country's capital, region and population.

<!-- CLI INTERACTIONS: what the user can do (the assignment requires this) -->
## CLI Interactions

- **Look up by name**: enter a country name to see its capital, region and population.
  Capital letters don't matter, so "canada" and "Canada" both work.
- **Unexpected input**: if you press Enter without typing anything, or type a name that
  doesn't exist, the program prints a clear message instead of crashing.
