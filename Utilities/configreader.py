import yaml
import configparser
from pathlib import Path

def get_config( ):
    file_path=Path(__file__).resolve().parent.parent/"Config"/"config.yaml"
    with open(file_path,"r") as f:
        data=yaml.safe_load(f)
        return data
# print(Configreader('url'))




