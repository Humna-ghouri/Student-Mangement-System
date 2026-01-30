class Student:
    """Student class to represent a student entity"""
    
    def __init__(self, student_id, name, age, grade, email, performance="Average"):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade
        self.email = email
        self.performance = performance
    
    def to_dict(self):
        """Convert student object to dictionary"""
        return {
            'student_id': self.student_id,
            'name': self.name,
            'age': self.age,
            'grade': self.grade,
            'email': self.email,
            'performance': self.performance
        }
    
    @staticmethod
    def from_dict(data):
        """Create student object from dictionary"""
        return Student(
            student_id=data['student_id'],
            name=data['name'],
            age=data['age'],
            grade=data['grade'],
            email=data['email'],
            performance=data.get('performance', 'Average')
        )
    
    def __str__(self):
        return f"Student(ID: {self.student_id}, Name: {self.name}, Grade: {self.grade})"
