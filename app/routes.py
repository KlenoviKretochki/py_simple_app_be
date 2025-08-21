from flask import request, abort

from app import app
from app.services.calendar_service import calendar_service

@app.route('/calendar/tasks', methods=['GET'])
def get_tasks():
  date = request.args.get('date')
  type = request.args.get('type')
  if not date:
    return abort(400)
  return calendar_service.get_tasks(date, type)

@app.route('/calendar/tasks/create', methods=['POST'])
def add_task():
  return calendar_service.add_task(request.json)