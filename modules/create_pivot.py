import pandas as pd
import numpy as np
from modules.utils import add_grand_total, merge_ref, sort_keep_grandtotal

#pivot_enroll
def create_pivot_enroll(df, group_col):
    pivot_enroll = df.pivot_table(
        index= group_col,
        columns= 'ProfileStatus',
        values= 'EnrolledDebt',
        aggfunc='sum',
        margins=True)
    pivot_enroll.fillna(0, inplace= True)
    pivot_enroll.rename(columns= {'All': 'Grand Total'}, index={'All': 'Grand Total'}, inplace= True)
    if 'Enrolled' in pivot_enroll.columns:
        cols = pivot_enroll.columns.tolist()
        cols.remove('Enrolled')
        cols.insert(0, 'Enrolled')
        pivot_enroll = pivot_enroll[cols]
    return pivot_enroll.reset_index()

#pivot_enroll_enrolled
def create_pivot_enroll_enrolled(
    df,
    group_col,
    sum_col,
    count_col,
    mean_col):
  pivot_enroll_enrolled = (
    df[df['ProfileStatus']== 'Enrolled']
    .groupby(group_col)
    .agg(
        **{sum_col: ('EnrolledDebt','sum'),
          count_col: ('EnrolledDebt','count'),
          mean_col: ('EnrolledDebt','mean')}
        )
    .reset_index()
  )
  pivot_enroll_enrolled = merge_ref(pivot_enroll_enrolled, group_col)
  pivot_enroll_enrolled = add_grand_total(pivot_enroll_enrolled, 'Grand Total', [sum_col, count_col], {mean_col:(sum_col, count_col)})
  return pivot_enroll_enrolled

#Pivot_billable
def create_pivot_billable(df, group_col):
  pivot_billable = (
      df
      .groupby(group_col)
      .agg(
        Total_Billable = ('ProfileID', 'count'),
        Has_Report = ('HasReport', lambda x: (x =='Yes').sum()),
        No_Report = ('HasReport', lambda x: (x =='No').sum()),
      )
      .reset_index()
  )
  pivot_billable = merge_ref(pivot_billable, group_col)
  pivot_billable = add_grand_total(pivot_billable, 'Grand Total', ['Total_Billable', 'Has_Report', 'No_Report'], {})

  pivot_billable['%_Has_Report'] = (pivot_billable['Has_Report'] / pivot_billable['Total_Billable'])

  pivot_billable[['Total_Billable', 'Has_Report', 'No_Report']] = (pivot_billable[['Total_Billable', 'Has_Report', 'No_Report']].fillna(0).astype(int))

  return pivot_billable


#PERFORMANCE
#Merge Billable & enrolled
def create_perform_report(df1, df2, group_col, sort_col):
  pivot_perform = df1.merge(df2, on= group_col, how='outer')
  pivot_perform.fillna(0, inplace= True)
  pivot_perform = sort_keep_grandtotal(pivot_perform, sort_by= sort_col, total_label= 'Grand Total', type= False)
  pivot_perform['Tỉ lệ convert'] = pivot_perform['Count_enrolled'] / pivot_perform['Total_Billable']

  pivot_perform['Tỉ lệ Target'] = ''
  return pivot_perform



#pivot_1stDraft
def create_pivot_1stdraft(df):
    pivot_1stDraft = df.pivot_table(
        index='Line', columns='Phân Loại', values='EnrolledDebt',
        aggfunc=['sum', 'count'],margins= True, margins_name='Grand Total', fill_value=0
    )

    pivot_1stDraft = pivot_1stDraft.reindex(columns=[('sum', '>60 days'), ('count', '>60 days'),
                                    ('sum', '<60 days'), ('count', '<60 days'),
                                    ('sum', 'Grand Total'), ('count','Grand Total')])

    pivot_1stDraft.columns = pd.MultiIndex.from_tuples([
        ('First Deposit Cleared Date - Enrolled date > 60 days', 'Sum of EnrolledDebt'),
        ('First Deposit Cleared Date - Enrolled date > 60 days', 'Count'),
        ('First Deposit Cleared Date - Enrolled date < 60 days', 'Sum of EnrolledDebt'),
        ('First Deposit Cleared Date - Enrolled date < 60 days', 'Count'),
        ('Grand Total', 'Sum of EnrolledDebt'),
        ('Grand Total', 'Count')
    ])


    pivot_1stDraft['Tỷ lệ First Payment Cleared Date - Enrolled date < 60 days'] = (
        pivot_1stDraft.iloc[:, 3] / pivot_1stDraft[('Grand Total', 'Count')]
    )
    pivot_1stDraft = pivot_1stDraft.reset_index()
    return pivot_1stDraft


#Pivot_Cancel
def create_pivot_cancel(df, group_col):
  pivot_cancel = df.pivot_table(
      index= group_col,
      columns= 'FirstDepositCleared',
      values= 'EnrolledDebt',
      aggfunc= ['sum', 'count'],
      margins= True,
      margins_name= 'Grand Total',
      fill_value= 0
  ).reset_index()

  pivot_cancel = pivot_cancel.reindex(columns=[
      (group_col, ''),
      ('sum', 1),('count', 1),
      ('sum', 0),('count', 0),
      ('sum', 'Grand Total'), ('count','Grand Total')
      ])
  pivot_cancel.columns = pd.MultiIndex.from_tuples([
      (group_col, ''),
      ('1st deposit cleared - No', 'Sum of enrolled debt'),
      ('1st deposit cleared - No', 'Count'),
      ('1st deposit cleared - Yes', 'Sum of enrolled debt'),
      ('1st deposit cleared - Yes', 'Count'),
      ('Grand Total', 'Sum'),
      ('Grand Total', 'Count')
  ])
  pivot_cancel[('Grand Total', 'Count')] = pivot_cancel[('Grand Total', 'Count')].fillna(0).astype(int)
  pivot_cancel = sort_keep_grandtotal(pivot_cancel, sort_by= ('Grand Total', 'Sum'), total_label= 'Grand Total', type= False)

  return pivot_cancel