from sqlalchemy import extract
from dateutil import parser

from app import db
from app.models.Task import Task

class CalendarService:
    def add_task(self, task_dto):
        task = Task(
            title = task_dto['title'],
            description = task_dto['description'],
            priority_level = task_dto['priorityLevel'],
            datetime = task_dto['dateTime'],
        )
        db.session.add(task)
        db.session.commit()
        return task.dto()

    def get_tasks(self, date, type):
        date = parser.parse(date)
        if type == 'month':
            res = Task.query.filter(
                extract('year', Task.datetime) == date.year,
                extract('month', Task.datetime) == date.month
            ).all()
            return list(map(lambda task: task.dto(), res))
        if type == 'day':
            res = Task.query.filter(
                extract('year', Task.datetime) == date.year,
                extract('month', Task.datetime) == date.month,
                extract('day', Task.datetime) == date.day
            ).all()
            return list(map(lambda task: task.dto(), res))


calendar_service = CalendarService()

__all__ = ['calendar_service']