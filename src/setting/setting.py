"""配置文件。"""

from datetime import date, datetime
from pathlib import Path
from typing import Any, Literal

from dotenv import find_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict
import tushare as ts
from tushare.pro.client import DataApi


class Setting(BaseSettings):
    """应用配置类。"""

    # 加载环境变量
    model_config = SettingsConfigDict(
        env_file=find_dotenv(),
        env_file_encoding="utf-8",
        # 忽略空的环境变量
        env_ignore_empty=True,
        extra="ignore",
        validate_default=False,
    )

    # DATA_DIR: str | Path = "data/"
    EXPORT_DIR: str | Path = "export/"

    TUSHARE_APIKEY: str

    TARGET_LIST: list

    N: int = 365 * 3

    TUSHARE_PRO: DataApi | None = None

    END_DATE: date = datetime.today()

    def model_post_init(self, context: Any) -> None:
        # self.DATA_DIR = Path(self.DATA_DIR)
        # self.DATA_DIR.mkdir(exist_ok=True)

        self.EXPORT_DIR = Path(self.EXPORT_DIR)
        self.EXPORT_DIR.mkdir(exist_ok=True)

        self.TUSHARE_PRO = ts.pro_api(self.TUSHARE_APIKEY)

    def get_data_path(self, fn: str):
        return self.DATA_DIR / fn


SETTING = Setting()  # type: ignore
