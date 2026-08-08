import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))  # để import được module/

from flask import Flask, render_template, send_file, request
from datetime import datetime
import pandas as pd

from modules.utils import build_report_html, export_excel
from Sales_report import build_sales_report   # hàm gói toàn bộ pipeline (load->transform->pivot)
from modules import handle_datetime

app = Flask(__name__)

@app.route('/')
def report():
    month_str = request.args.get('month')  # ví dụ '2026-05'
    report_month = pd.Timestamp(month_str) if month_str else handle_datetime.report_month

    report_sections = build_sales_report(report_month)
    body_html = build_report_html(report_sections)

    return render_template('report.html', body=body_html, month=report_month.strftime('%m/%Y'))

@app.route('/download-excel')
def download_excel():
    month_str = request.args.get('month')
    report_month = pd.Timestamp(month_str) if month_str else handle_datetime.report_month

    report_sections = build_sales_report(report_month)
    path = export_excel(report_sections, "Đã xuất báo cáo ra", f'output/Sale_report_{report_month.strftime("%Y%m")}.xlsx')

    return send_file(path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
