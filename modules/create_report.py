import pandas as pd
import numpy as np
from modules.create_pivot import create_pivot_enroll, create_pivot_enroll_enrolled, create_perform_report, create_pivot_1stdraft, create_pivot_billable, create_pivot_cancel


#4 nhóm report: Enroll, Performance, First draft clear, Cancel

#ALL PIVOT
def create_all_pivot(dataset):
    
    # Re-assign references after merge to reflect updated DataFrames
    df_enroll = dataset['df_enroll']
    df_billable = dataset['df_billable']
    df_1stDraft = dataset['df_1stDraft']
    df_cancel = dataset['df_cancel']
    
    #Pivot Enroll
    pivot_enroll_line = create_pivot_enroll(df_enroll, 'Line')
    
    df_enroll_Vie = df_enroll[df_enroll['Line'] == 'Vietnamese']
    df_enroll_Eng = df_enroll[df_enroll['Line'] == 'English']

    pivot_enroll_Eng_vendor = create_pivot_enroll(df_enroll_Eng, 'Vendor')

    #Pivot Enroll enrolled
    pivot_enroll_enrolled_line = create_pivot_enroll_enrolled(df_enroll, 'Line', 'Total_Enrolled_Debt', 'Count', 'Average')
    pivot_enroll_enrolled_Vie_agent = create_pivot_enroll_enrolled(df_enroll_Vie, 'SalesAssignee', 'Total_Enrolled_Debt', 'Count_enrolled', 'Average')
    pivot_enroll_enrolled_Vie_vendor = create_pivot_enroll_enrolled(df_enroll_Vie, 'Vendor', 'Total_Enrolled_Debt', 'Count_enrolled', 'Average')
    pivot_enroll_enrolled_Vie_vendor = pivot_enroll_enrolled_Vie_vendor.drop(columns=['Line']).sort_values(by='Vendor1')


    #Pivot_billable
    df_billable_Vie = df_billable[df_billable['Line'] == 'Vietnamese']

    pivot_billable_agent = create_pivot_billable(df_billable_Vie, 'SalesAssignee')
    pivot_billable_vendor = create_pivot_billable(df_billable_Vie, 'Vendor').drop(columns=['Line']).sort_values(by='Vendor1')


    #AGENT PERFORMANCE
    pivot_perform_agent = create_perform_report(pivot_billable_agent, pivot_enroll_enrolled_Vie_agent, ['Agent', 'Position'], 'Total_Enrolled_Debt')
    pivot_perform_agent['Note'] = ''

    #VENDOR PERFORMANCE
    pivot_perform_vendor = create_perform_report(pivot_billable_vendor, pivot_enroll_enrolled_Vie_vendor, ['Vendor', 'Vendor1'], 'Vendor1')
    pivot_perform_vendor['Target'] = ''
    cols = pivot_perform_vendor.columns.tolist()
    cols.remove('Vendor1')
    cols.insert(0, 'Vendor1')
    cols.remove('Target')
    cols.insert(3, 'Target')
    cols.remove('Tỉ lệ Target')
    cols.insert(4, 'Tỉ lệ Target')

    pivot_perform_vendor = pivot_perform_vendor[cols]
    

    #Pivot_1stDraft
    pivot_1stDraft = create_pivot_1stdraft(df_1stDraft)
    
    
    #Pivot cancel
    df_cancel_Vie = df_cancel[df_cancel['Line']=='Vietnamese']
    df_cancel_Eng = df_cancel[df_cancel['Line']=='English']
    
    #Pivot Cancel Vie
    pivot_cancel_Vie_agent = create_pivot_cancel(df_cancel_Vie, 'SalesAssignee')
    pivot_cancel_Vie_dispo = create_pivot_cancel(df_cancel_Vie, 'CancelDisposition')

    #Pivot Cancel Eng
    pivot_cancel_Eng_vendor = create_pivot_cancel(df_cancel_Eng, 'Vendor', )
    pivot_cancel_Eng_dispo = create_pivot_cancel(df_cancel_Eng, 'CancelDisposition')


    report_sections = {
        'ENROLL': [
            ('Enrolled theo Line', pivot_enroll_line),
            ('Enrolled theo Vendor (English)', pivot_enroll_Eng_vendor),
            ('Enrolled - Debt theo Line', pivot_enroll_enrolled_line),
        ],
        'PERFORMANCE': [
            ('Performance theo Agent', pivot_perform_agent),
            ('Performance theo Vendor', pivot_perform_vendor),
        ],
        'FIRST DRAFT CLEAR': [
            ('Cleared 1st payment', pivot_1stDraft),
        ],
        'CANCEL': [
            ('Cancel theo Agent (Vietnamese)', pivot_cancel_Vie_agent),
            ('Cancel theo Disposition (Vietnamese)', pivot_cancel_Vie_dispo),
            ('Cancel theo Vendor (English)', pivot_cancel_Eng_vendor),
            ('Cancel theo Disposition (English)', pivot_cancel_Eng_dispo),
        ],
    }
    return report_sections