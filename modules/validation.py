import pandas as pd
from IPython.display import display, HTML
from modules import handle_datetime


#Check duplicate
def warning_duplicate(df, column_name):
  if (~df[column_name].nunique() == df.shape[0]):
     duplicate = df[df.duplicated(subset=[column_name], keep = False)]
     print(f'Warning:{df} Có {duplicate.shape[0]} dữ liệu trùng')

#Handle new vendor after merge
def handle_new_vendor(df, df_line, df_agent):
    agent_list= set(df_agent['Agent'])
    vendor_list = set(df_line['Vendor'])
    
    #New vendor
    new_vendor = df.loc[~df['Vendor'].isin(vendor_list), 'Vendor']
    if (new_vendor.shape[0] > 0):
        print(f'New vendor:')
        display(new_vendor)

    #Unknow line vendor
    #Check với agent
    mask = df['Line']. eq('Unknown')
    df.loc[mask & (df['SalesAssignee'].isin(agent_list)), 'Line'] = 'Vietnamese'
    vendor_unknown_line = df.loc[mask & (~df['SalesAssignee'].isin(agent_list)), 'Vendor']

    if (vendor_unknown_line.shape[0] > 0):
        print(f'Vendor unknown line:')
        display(vendor_unknown_line)
        
    return df

def fix_status(df,month_end):
    need_fix_status = pd.DataFrame()
    need_fix_status = pd.concat([need_fix_status, df[(df['PausedDate'] > month_end) |
                                                (df['CancellationDate'] > month_end) |
                                                (df['DraftRecoveryDate'] > month_end)
                                                ]])
    return need_fix_status


  
def data_validation(dataset, df_line, df_agent):
    #Check dup profile ID
    for key, df in dataset.items():
        warning_duplicate(df, 'ProfileID') 
       
    #Handle_new_vendor
    for key, df in dataset.items():
        df = handle_new_vendor(df, df_line, df_agent)
        dataset[key] = df
       
    #Check status need to fix: profile with status updated after month end
    month_end = handle_datetime.month_end
    
    for key, df in dataset.items():
        need_fix_status = fix_status(df,month_end)
        need_fix_cnt = need_fix_status.shape[0]
        if (need_fix_cnt > 0):
            print(f'Data {key} has {need_fix_status.shape[0]} row need to check and change status back to before month end:')
            print(need_fix_status)
        else:
            print(f'{key}: No row need to fix status')
       
    return dataset
