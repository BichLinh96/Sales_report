import pandas as pd

data_name = {
        'enroll': 'df_enroll',
        'billable': 'df_billable',
        '1stDraft': 'df_1stDraft',
        'cancel': 'df_cancel',
    }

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

line_cols = ['Vendor', 'Vendor1', 'Line']

agent_cols= ['Agent', 'Position']

renaming = {
    'ID': 'ProfileID',
    'ProfileId': 'ProfileID',
    'Assignee':'SalesAssignee',
    'Name': 'ClientName',
    'CampaignName': 'Campaign',
    'CancelledDate': 'CancellationDate',
    'CancelDeposition': 'CancelDisposition',
    'FirstPaymentClearedDate': 'FirstDepositClearedDate',
    'VendorName': 'Vendor',
}


