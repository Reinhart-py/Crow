# Crow v2.0 (Accurate)

Crow is a high-concurrency username hunting tool for GitHub, designed to check the availability of usernames with 2 and 3 characters, and notifies via Telegram when available ones are found.

## Features

- Checks 2 and 3 character username combinations on GitHub.
- Telegram notification for available usernames.
- Proxy support for high concurrency and avoiding rate limits.
- Customizable concurrency and timeout settings.
- Real-time progress and speed reporting.

## Usage

### Prerequisites

- Python 3.7+
- Required packages: `aiohttp`

Install dependencies:
```bash
pip install aiohttp
```

### Getting Started

1. Clone this repository:
    ```bash
    git clone https://github.com/Reinhart-py/Crow.git
    cd Crow
    ```

2. Prepare proxies (optional):
    - Add proxies (one per line) to `proxies.txt` in the root folder.

3. Run the script:
    ```bash
    python crow.py
    ```

4. Follow the prompts:
    - Enter your Telegram Bot Token.
    - Enter your Telegram Chat ID.
    - Choose whether to use proxies.

Available usernames are saved in `hits.txt`.

## Configuration

- `CONCURRENCY`: Controls simultaneous requests (default: 1500).
- `TIMEOUT`: Request timeout in seconds (default: 10).

## Acknowledgements

- Developed by [Reinhart](https://www.reinhart.pages.dev)
- Telegram: [@kiri0507](https://t.me/kiri0507)

## License

MIT License
