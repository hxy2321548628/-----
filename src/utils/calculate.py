from pandas import DatetimeIndex, Series


def cal_perc_now(series: Series):
    if type(series.index) is not DatetimeIndex:
        raise ValueError("index must DatetimeIndex")
    series = series.sort_index()
    return (series.iloc[-1] - series.min()) / (series.max() - series.min())

