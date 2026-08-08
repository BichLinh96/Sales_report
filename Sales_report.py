from modules.loader import load_data, load_ref_data
from modules.transform import handle_dataset, transform_data
from modules.exploration import data_exploration
from modules.validation import data_validation
from modules.create_report import create_all_pivot
from modules.utils import build_report_html
from modules import handle_datetime


def build_sales_report(report_month):
    
    #load data
    dataset = load_data()
    df_line, df_agent = load_ref_data()
    
    #transform data
    dataset = transform_data(dataset, df_line)
    #data_exploration(dataset['df_enroll'])
    
    #data validation
    dataset = data_validation(dataset, df_line, df_agent)
    
    #Handle data
    dataset = handle_dataset(dataset)
    
    #Create reports
    create_all_pivot(dataset)

    
    #Display report
    report_sections = create_all_pivot(dataset)
    
    # full_html = (f"<h1 style='color:#1F4E78; font-family:Segoe UI, Arial, sans-serif;'>"
    #              f"BÁO CÁO TỔNG HỢP THÁNG {report_month.strftime('%m.%Y')}</h1>")
    
    # display_report_html(report_sections)


    # #Export excel
    # output_file = 'output/pivot_tables_report.xlsx'
    # export_report_excel(report_sections, output_file)
    return report_sections
