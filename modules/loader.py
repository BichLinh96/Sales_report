import pandas as pd
from modules import data_structure



#Load reference data
def load_ref_data():
    ref_link = 'data/Ref.xlsx'
    
    #Line
    try:
      df_line = pd.read_excel(ref_link, sheet_name='Line').fillna('')
    except FileNotFoundError:
      print(f"Warning: File 'Ref.xlsx' not found. Initializing an empty DataFrame for 'df_line'.")
      df_line = pd.DataFrame(columns=line_cols)
      
    #Agent
    try:
      df_agent = pd.read_excel(ref_link, sheet_name='Agent').fillna('')
    except FileNotFoundError:
      print(f"Warning: File 'Ref.xlsx' not found. Initializing an empty DataFrame for 'df_agent'.")
      df_agent = pd.DataFrame(columns=agent_cols)
      
    return df_line, df_agent

#Load data
def load_data():
    #Link
    datalinks = {
        'df_enroll': 'data/Enrolled_052026.xlsx',
        'df_billable': 'data/Billable_052026.xlsx',
        'df_1stDraft': 'data/First_Draft_Cleared_052026.xlsx',
        'df_cancel': 'data/Cancelled_052026.xlsx',
    }
    
    #Get columns
    # col_to_get= ['ProfileID',
    #              'ClientName',
    #              'Campaign',
    #              'HasReport',
    #              'BillingStatus',
    #              'BillingDate',
    #              'ProfileStatus',
    #              'EnrolledDate',
    #              'EnrolledDebt',
    #              'SalesAssignee',
    #              'FirstDepositClearedDate',
    #              'PausedDate',
    #              'CancellationDate',
    #              'DraftRecoveryDate',
    #              'Vendor',
    #              'CancelDisposition']

    # line_cols = ['Vendor', 'Vendor1', 'Line']
    # agent_cols= ['Agent', 'Position']

    col_to_get = data_structure.col_to_get
    line_cols = data_structure.line_cols
    agent_cols = data_structure.agent_cols
    
    #dataset
    dataset = {}
    for key, link in datalinks.items():
      try:
        dataset[key] = pd.read_excel(link)
      except FileNotFoundError:
        print(f"Warning: File '{link}' not found. Initializing an empty DataFrame for '{key}'.")
        dataset[key] = pd.DataFrame(columns=col_to_get)

      
    return dataset