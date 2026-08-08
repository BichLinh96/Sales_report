import pandas as pd

#Month end of report month
month_end = pd.Timestamp.today().replace(day=1) - pd.Timedelta(days=1)
report_month = pd.Timestamp.today().replace(day=1) - pd.Timedelta(days=1)
