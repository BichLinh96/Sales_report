import pandas as pd
from modules import data_structure


# renaming = {
#     'ID': 'ProfileID',
#     'ProfileId': 'ProfileID',
#     'Assignee':'SalesAssignee',
#     'Name': 'ClientName',
#     'CampaignName': 'Campaign',
#     'CancelledDate': 'CancellationDate',
#     'CancelDeposition': 'CancelDisposition',
#     'FirstPaymentClearedDate': 'FirstDepositClearedDate',
#     'VendorName': 'Vendor',
# }

renaming = data_structure.renaming
col_to_get = data_structure.col_to_get
#chuẩn hóa tên columns
def rename_columns(df, renaming):
    #Xóa space
    df.columns = df.columns.str.replace(' ', '')
    #Đổi tên
    df.rename(columns= renaming, inplace= True)
    return df


#Chỉnh datatype date
def convert_date_col(df):
    date_cols = [col for col in df.columns if 'Date' in col]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors='coerce').dt.normalize()
    return df

def transform_data(dataset, df_line):
    for key, df in dataset.items():
        #Rename columns
        df = rename_columns(df, renaming)
        
        #Reindex    
        df = df.reindex(columns=col_to_get)
        
        #Chỉnh datatype date columns
        df = convert_date_col(df)
        
        #Chuẩn hóa data profile status
        df['ProfileStatus'] = df['ProfileStatus'].str.title()

        #Xóa dấu $ tại cột EnrolledDebt
        if df['EnrolledDebt'].dtype == 'object':
            df['EnrolledDebt'] = df['EnrolledDebt'].str.replace('$', '').astype(float)
       
        #Merge LINE
        df = df.merge(right=df_line, on='Vendor', how='left')
        
        dataset[key] = df
    return dataset
    
#Xử lý df_enroll
def handle_df_enroll(df):
    #Tạm thời chưa có gì để xử lý
    return df
    
#Xử lý df_billable
def handle_df_billable(df):
    df = df[(df['Line'] == 'Vietnamese') & (df['BillingStatus'] == 'BILLABLE')]
    return df

#Xử lý df_1stDraft
def handle_df_1stDraft(df):
    df = df[df['ProfileStatus'] == 'Enrolled']
    df['Days'] = (df['FirstDepositClearedDate'].dt.normalize() - df['EnrolledDate'].dt.normalize()).dt.days
    df['Phân Loại'] = df['Days'].apply(lambda x: ">60 days" if x >= 60 else "<60 days" )
    return df


#Xử lý df_cancel
def handle_df_cancel(df):
    df = df[df['ProfileStatus'] == 'Cancelled']
    df['FirstDepositCleared'] = df['FirstDepositClearedDate'].apply(lambda x: 1 if pd.notna(x) else 0 )
    return df

#Xử lý dataset
def handle_dataset(dataset):
    dataset['df_enroll'] = handle_df_enroll(dataset['df_enroll'])
    dataset['df_billable'] = handle_df_billable(dataset['df_billable'])
    dataset['df_1stDraft'] = handle_df_1stDraft(dataset['df_1stDraft'])
    dataset['df_cancel'] = handle_df_cancel(dataset['df_cancel'])
    return dataset


        
