
import pandas as pd
import numpy as np


#Load data
datalinks = {
    'enroll': 'Enrolled_052026.xlsx',
    'billable': 'Billable_052026.xlsx',
    '1stDraft': 'First_Draft_Cleared_052026.xlsx',
    'cancel': 'Cancelled_052026.xlsx',
}
#Get columns
col_to_get= ['ProfileID',
             'ClientName',
             'Campaign',
             'HasReport',
             'BillingStatus',
             'BillingDate',
             'ProfileStatus',
             'EnrolledDate',
             'EnrolledDebt',
             'SalesAssignee',
             'FirstDepositClearedDate',
             'PausedDate',
             'CancellationDate',
             'DraftRecoveryDate',
             'Vendor',
             'CancelDisposition']

dataset = {}
for key, link in datalinks.items():
  try:
    dataset[key] = pd.read_excel(link)
  except FileNotFoundError:
    print(f"Warning: File '{link}' not found. Initializing an empty DataFrame for '{key}'.")
    dataset[key] = pd.DataFrame(columns=col_to_get)

line_cols = ['Vendor', 'Vendor1', 'Line']
try:
  df_line = pd.read_excel('Ref.xlsx', sheet_name='Line').fillna('')
except FileNotFoundError:
  print(f"Warning: File 'Ref.xlsx' not found. Initializing an empty DataFrame for 'df_line'.")
  df_line = pd.DataFrame(columns=line_cols)

agent_cols= ['Agent', 'Position']
try:
  df_agent = pd.read_excel('Ref.xlsx', sheet_name='Agent').fillna('')
except FileNotFoundError:
  print(f"Warning: File 'Ref.xlsx' not found. Initializing an empty DataFrame for 'df_agent'.")
  df_agent = pd.DataFrame(columns=agent_cols)