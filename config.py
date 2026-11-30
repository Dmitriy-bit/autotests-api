import platform
import sys
from pydantic import BaseModel, HttpUrl, FilePath, DirectoryPath
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Self


class HTTPClientConfig(BaseModel):
    url: HttpUrl
    timeout: float

    @property
    def client_url(self) -> str:
        return str(self.url)


class TestDataConfig(BaseModel):
    image_png_file: FilePath


class Settings(BaseSettings):
    """
    Модель с настройками проекта.
    """
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="."
    )
    test_data: TestDataConfig
    http_client: HTTPClientConfig
    allure_results_dir: DirectoryPath
    os_info: str
    python_version: str

    @classmethod
    def initialize(cls) -> Self:
        allure_results_dir = DirectoryPath("./allure-results")
        allure_results_dir.mkdir(exist_ok=True)  # Создаём папку "allure-results", если её нет.

        os_info = f'{platform.system()}, {platform.release()}'  # Название и версия ОС.
        python_version = f'{sys.version}'  # Версия интерпретатора Python.

        return Settings(allure_results_dir=allure_results_dir, os_info=os_info, python_version=python_version)


settings = Settings.initialize()
print(settings)
