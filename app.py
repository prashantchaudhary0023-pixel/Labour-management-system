from flask import Flask, render_template, request, redirect, url_for
from services.labour_service import LabourService
from services.attendance_service import AttendanceService

app = Flask(__name__)

labour_service = LabourService()
attendance_service = AttendanceService()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/labours')
def list_labours():
    labours = labour_service.list_labours()
    return render_template('list_labours.html', labours=labours)

@app.route('/add_labour', methods=['GET', 'POST'])
def add_labour():
    if request.method == 'POST':
        labour_id = request.form['labour_id']
        name = request.form['name']
        daily_wage = request.form['daily_wage']
        try:
            daily_wage = float(daily_wage)
            labour_service.add_labour(labour_id, name, daily_wage)
            return redirect(url_for('list_labours'))
        except Exception as e:
            return render_template('add_labour.html', error=str(e))
    return render_template('add_labour.html')

@app.route('/mark_attendance', methods=['GET', 'POST'])
def mark_attendance():
    labours = labour_service.list_labours()
    if request.method == 'POST':
        labour_id = request.form['labour_id']
        date = request.form['date']
        hours = request.form['hours']
        try:
            hours = float(hours)
            attendance_service.mark_attendance(labour_id, date, hours)
            return redirect(url_for('index'))
        except Exception as e:
            return render_template('mark_attendance.html', labours=labours, error=str(e))
    return render_template('mark_attendance.html', labours=labours)

@app.route('/view_attendance', methods=['GET', 'POST'])
def view_attendance():
    records = []
    if request.method == 'POST':
        labour_id = request.form['labour_id']
        year = int(request.form['year'])
        month = int(request.form['month'])
        records = attendance_service.get_attendance(labour_id, year, month)
    labours = labour_service.list_labours()
    return render_template('view_attendance.html', labours=labours, records=records)

@app.route('/monthly_summary', methods=['GET', 'POST'])
def monthly_summary():
    summary = {}
    if request.method == 'POST':
        labour_id = request.form['labour_id']
        year = int(request.form['year'])
        month = int(request.form['month'])
        summary = attendance_service.monthly_summary(labour_id, year, month)
        hourly_rate = summary['daily_wage'] / 8
        summary['overtime_pay'] = summary['total_overtime_hours'] * hourly_rate
        summary['total_pay'] = (summary['days_worked'] * summary['daily_wage']) + summary['overtime_pay']
    labours = labour_service.list_labours()
    return render_template('monthly_summary.html', labours=labours, summary=summary)

if __name__ == '__main__':
    app.run(debug=True)
