"""Проверка загрузки и получения учебного объекта."""
import os
from pathlib import Path

import boto3
from botocore.config import Config
from dotenv import load_dotenv


def main():
    load_dotenv()
    names = ("STORAGE_ENDPOINT", "STORAGE_BUCKET", "STORAGE_ACCESS_KEY",
             "STORAGE_SECRET_KEY", "STORAGE_REGION")
    values = {name: os.getenv(name) for name in names}
    if any(not values[name] for name in names):
        raise SystemExit("Заполните переменные STORAGE_* в локальном .env")
    client = boto3.client(
        "s3", endpoint_url=values["STORAGE_ENDPOINT"],
        aws_access_key_id=values["STORAGE_ACCESS_KEY"],
        aws_secret_access_key=values["STORAGE_SECRET_KEY"],
        region_name=values["STORAGE_REGION"],
        config=Config(s3={"addressing_style": "path"}),
    )
    bucket = values["STORAGE_BUCKET"]
    source = Path("uploads/test.txt")
    target = Path("uploads/downloaded_test.txt")
    client.upload_file(str(source), bucket, "lab9/test.txt")
    print("Файл успешно загружен")
    client.download_file(bucket, "lab9/test.txt", str(target))
    if source.read_bytes() != target.read_bytes():
        raise RuntimeError("Содержимое не совпадает")
    print("Файл успешно получен. Содержимое совпадает.")


if __name__ == "__main__":
    main()
