from datetime import date

import pandas as pd

from src.setting.logger import get_logger
from src.setting.setting import SETTING
from src.utils.calculate import cal_perc_now
from src.utils.date import get_last_workdate, get_today_date
from src.utils.plot import plot_pb_perc, plot_pe_perc


logger = get_logger(__name__)


def analysis_index(
    ts_code: str,
    name: str = "",
    end_date: date | None = None,
    N: int = 365 * 3,
    save_fig=True,
    show_fig=False
):
    if end_date is None:
        end_date = get_today_date()
    start_date = get_last_workdate(end_date, N)

    # 获取对应指标
    index_feature_df = SETTING.TUSHARE_PRO.index_dailybasic(
        ts_code=ts_code,
        start_date=start_date.strftime("%Y%m%d"),
        end_date=end_date.strftime("%Y%m%d"),
        fields="ts_code,trade_date,pb,pe",
    )
    index_feature_df["trade_date"] = pd.to_datetime(index_feature_df.trade_date)
    index_feature_df = index_feature_df.set_index("trade_date")
    index_feature_df

    if len(index_feature_df) == 0:
        logger.info(f"没有{name}数据")
        return


    pe_perc = cal_perc_now(index_feature_df.pe)
    logger.info(f"{start_date.strftime("%Y-%m-%d")}-{start_date.strftime("%Y-%m-%d")}: 当前 <市盈率> 占历史百分比为 {pe_perc:.2f}")
    pb_perc = cal_perc_now(index_feature_df.pb)
    logger.info(f"{start_date.strftime("%Y-%m-%d")}-{start_date.strftime("%Y-%m-%d")}: 当前 <市净率> 占历史百分比为 {pb_perc:.2f}")

    max_feature = max(pe_perc,pb_perc)
    if max_feature <0.4:
        logger.info("可以定投...")
    elif max_feature<0.8:
        logger.info("停止定投")
    else:
        logger.info("开始清仓！")


    fig1, ax1 = plot_pe_perc(index_feature_df.pe, name,show_fig)
    fig2, ax2 = plot_pb_perc(index_feature_df.pb, name,show_fig)

    export_dir = SETTING.EXPORT_DIR / f"{start_date.strftime("%Y-%m-%d")}-{start_date.strftime("%Y-%m-%d")}"
    export_dir.mkdir(exist_ok=True)
    if save_fig:
        fig1.savefig(export_dir / f"{ts_code}-pe.svg")
        fig2.savefig(export_dir / f"{ts_code}-pb.svg")
