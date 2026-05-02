from datetime import date, datetime, timedelta

from chinese_calendar import is_workday


def get_today_date():
    return datetime.today().date()


def get_last_workdate(base_date: date, n: int) -> date:
    target_date = base_date - timedelta(days=n)
    while not is_workday(target_date):
        if n>0:
            target_date = target_date - timedelta(days=1)
        elif n<0:
            target_date = target_date - timedelta(days=-1)

    return target_date


if __name__=='__main__':

    today_date = get_today_date()

    # 获取前1天的日期
    last_work_date = get_last_workdate(today_date,1)

    # 判断是否是工作日（自动考虑中国法定节假日和调休）
    is_weekday = is_workday(today_date)

    print(f"今天的日期: {today_date}")
    print(f"是否是工作日: {is_workday(today_date)}")
    print(f"前三天的日期: {last_work_date}")
    print(f"前三天是否是工作日: {is_workday(last_work_date)}")
