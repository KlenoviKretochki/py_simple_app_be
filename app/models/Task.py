from app import db

class Task(db.Model):
    __tablename__ = 'tasks'
    id = db.Column(db.Integer, primary_key=True)
    priority_level = db.Column(db.String(255))
    datetime = db.Column(db.DateTime)
    title = db.Column(db.String(255))
    description = db.Column(db.String(255))

    def __init__(self, priority_level, datetime, title, description):
        self.priority_level = priority_level
        self.datetime = datetime
        self.title = title
        self.description = description

    def dto(self):
        return {
            'id': self.id,
            'priorityLevel': self.priority_level,
            'dateTime': self.datetime.isoformat() + 'Z',
            'title': self.title,
            'description': self.description
        }