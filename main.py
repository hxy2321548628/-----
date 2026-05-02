# %%%
from datetime import date

from src.setting import SETTING, get_logger
from src.utils.date import get_today_date
from src.workflow.workflow import analysis_index


logger = get_logger(__name__)
# %%
# 获取所有的指数信息
index_info_df = SETTING.TUSHARE_PRO.index_basic()
index_info_df

# %%
# 筛选出需要的指数

index_info_df = index_info_df[index_info_df.name.isin(SETTING.TARGET_LIST)]

# %%
for _, row in index_info_df[["ts_code", "name"]].iterrows():
    logger.info(f"开始分析{row["ts_code"]}:{row["name"]}")
    analysis_index(
        ts_code=row["ts_code"], name=row["name"], N=SETTING.N, end_date=SETTING.END_DATE, show_fig=False
    )

# %%
