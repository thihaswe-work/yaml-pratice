# Config Loader (YAML + .env + TXT Includes)

## Overview

This project demonstrates a simple configuration system that combines:

- `.env` file for environment variables
- `config.yaml` for main application configuration
- `.txt` files for large or sensitive content (certificates, keys, messages)

It allows centralized configuration while keeping secrets and large text separate from code.

---

## Features

### 1. Environment Variables (.env)

Supports loading runtime configuration such as:

- database credentials
- API keys
- application settings

Example usage in YAML:

```yaml
app:
  name: ${APP_NAME}
  env: ${APP_ENV}
```
# yaml-pratice
