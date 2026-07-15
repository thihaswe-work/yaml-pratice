# YAML Config Loader

A Python utility for loading YAML configuration files with support for environment variables and file includes.

## Features

- Load configuration from `config.yaml`
- Substitute environment variables using `${VAR_NAME}` syntax
- Include content from external files using `!include` directive
- Support for `.env` files via `python-dotenv`

## Project Structure

```
yaml-pratice/
├── config.yaml              # Main configuration file
├── load_config.py           # Configuration loader script
├── .env                     # Environment variables
├── config/
│   └── log_path.txt         # Log file path configuration
├── secrets/
│   ├── ssl_cert.txt         # SSL certificate
│   ├── ssl_key.txt          # SSL private key
│   └── private_key.txt      # Application private key
└── texts/
    ├── welcome_message.txt  # Welcome message template
    └── terms.txt            # Terms and conditions
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/yaml-pratice.git
cd yaml-pratice
```

2. Install dependencies:
```bash
pip install pyyaml python-dotenv
```

## Usage

1. Configure environment variables in `.env` file:
```env
APP_NAME=MyApplication
APP_ENV=production
DB_HOST=localhost
# Add more variables as needed
```

2. Run the loader:
```bash
python load_config.py
```

## Configuration Syntax

### Environment Variables
```yaml
app:
  name: ${APP_NAME}
  env: ${APP_ENV}
```

### File Includes
```yaml
security:
  ssl_cert: !include ./secrets/ssl_cert.txt
```

## License

MIT