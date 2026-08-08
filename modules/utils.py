import pandas as pd
import xlsxwriter
from modules.loader import load_ref_data
from modules.format_table import render_section
from IPython.display import display, HTML
from modules.format_table import create_report_excel



# Thêm dòng Grand Total
def add_grand_total(df, label_col, sum_col, rate_col):
  first_col = df.columns[0]
  grand_total = pd.DataFrame({
      first_col: [label_col],
  })
  for col in sum_col:
    grand_total[col] = df[col].sum()
  for col, (numerator, denominator) in rate_col.items():
    grand_total[col] = grand_total[numerator].div(grand_total[denominator])

  df = pd.concat([df, grand_total])
  return df


# #Sort but keep grand total
def sort_keep_grandtotal(df,sort_by,total_label,type):
  total_row = df[df.iloc[:,0]==total_label]
  df = df[df.iloc[:,0]!=total_label]
  df = df.sort_values(by= sort_by, ascending= type)
  df = pd.concat([df,total_row])
  return df


#Merge_ref
def merge_ref(df, right_col):
  df_line, df_agent = load_ref_data()
  
  if (right_col == 'SalesAssignee'):
    df_merge = df_agent.merge(df, left_on='Agent', right_on= right_col, how='outer')
    df_merge['Agent'] = df_merge['Agent'].fillna(df_merge['SalesAssignee'])
    df_merge.drop(columns = ['SalesAssignee'], inplace=True)
  elif (right_col == 'Vendor'):
    df_merge = df_line.merge(df, on= right_col, how='inner')

  else:
    df_merge = df

  return df_merge


def build_report_html(report_sections):
    full_html = ""
    for section_title, tables in report_sections.items():
        full_html += render_section(section_title, tables)

    return full_html
   

def wrap_as_document(body_html: str, title: str = "Báo cáo") -> str:
    """Bọc thành 1 file HTML hoàn chỉnh — dùng khi cần mở bằng trình duyệt hoặc trả về từ web server."""
    return f"<html><head><meta charset='utf-8'><title>{title}</title></head><body>{body_html}</body></html>"


def export_excel(content, message, output_file):
    wb = xlsxwriter.Workbook(output_file)
    create_report_excel(workbook=wb, report_sections=content)
    print(f"{message}: {output_file}")
    return output_file