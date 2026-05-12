import os
import yaml
from dotenv import load_dotenv

load_dotenv()

class Loader(yaml.SafeLoader):
    pass

# ---- !include handler ----
def include_constructor(loader, node):
    filename = loader.construct_scalar(node)
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read()

Loader.add_constructor('!include', include_constructor)

# ---- remove wrong implicit resolver ----
# ❌ THIS WAS WRONG (remove it)
# Loader.add_implicit_resolver('!env', pattern=None, first=['$'])

# ---- instead just preprocess env variables ----
def load_yaml_with_env(path):
    with open(path, "r", encoding="utf-8") as f:
        content = os.path.expandvars(f.read())
    return yaml.load(content, Loader=Loader)

config = load_yaml_with_env("config.yaml")

print(config)