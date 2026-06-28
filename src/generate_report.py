from fpdf import FPDF
import pandas as pd

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'HR Analytics - Business Report', 0, 1, 'C')
        self.ln(5)

    def section(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1)
        self.ln(2)

    def body_text(self, text):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 6, text)
        self.ln(2)

df = pd.read_csv('data/processed/hr_employee_attrition_enhanced.csv')

pdf = PDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

pdf.section('1. Executive Summary')
total = len(df)
attrition_count = df['attrition_flag'].sum()
attrition_rate = round(attrition_count / total * 100, 2)
avg_age = round(df['age'].mean(), 1)
avg_income = round(df['monthly_income'].mean(), 0)
avg_tenure = round(df['years_at_company'].mean(), 1)

pdf.body_text(
    f'Total Employees: {total}\n'
    f'Attrition Rate: {attrition_rate}%\n'
    f'Average Age: {avg_age}\n'
    f'Average Monthly Income: ${avg_income}\n'
    f'Average Tenure: {avg_tenure} years\n'
)

pdf.section('2. Key Findings')
dept_att = df.groupby('department')['attrition_flag'].mean().sort_values(ascending=False)
pdf.body_text(f'Department with highest attrition: {dept_att.index[0]} ({round(dept_att.iloc[0]*100,2)}%)')

role_att = df.groupby('job_role')['attrition_flag'].mean().sort_values(ascending=False)
pdf.body_text(f'Job role with highest attrition: {role_att.index[0]} ({round(role_att.iloc[0]*100,2)}%)')

ot_att = df.groupby('overtime')['attrition_flag'].mean()
pdf.body_text(f'Overtime employees attrition: {round(ot_att.get("Yes",0)*100,2)}% vs No Overtime: {round(ot_att.get("No",0)*100,2)}%')

pdf.section('3. Recommendations')
pdf.body_text(
    '1. Focus retention efforts on Sales department and Sales Representative roles.\n'
    '2. Reduce overtime requirements, especially for high-risk groups.\n'
    '3. Improve work-life balance policies.\n'
    '4. Review compensation for younger employees and entry-level roles.\n'
    '5. Increase job satisfaction through engagement programs.\n'
    '6. Target retention at 1-3 year tenure mark (highest attrition period).'
)

pdf.section('4. Attrition Breakdown')
for dept in df['department'].unique():
    subset = df[df['department'] == dept]
    rate = round(subset['attrition_flag'].mean() * 100, 2)
    pdf.body_text(f'{dept}: {len(subset)} employees, {rate}% attrition')

pdf.output('reports/HR_Analytics_Business_Report.pdf')
print("Business report generated: reports/HR_Analytics_Business_Report.pdf")
