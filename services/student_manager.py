import json
import os
from models.student import Student

class StudentManager:
    """Manager class for student CRUD operations"""
    
    def __init__(self, data_file='data/students.json'):
        self.data_file = data_file
        self.students = []
        self.load_students()
    
    def load_students(self):
        """Load students from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.students = [Student.from_dict(s) for s in data]
            except json.JSONDecodeError:
                self.students = []
        else:
            os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
            self.students = []
    
    def save_students(self):
        """Save students to JSON file"""
        with open(self.data_file, 'w') as f:
            data = [s.to_dict() for s in self.students]
            json.dump(data, f, indent=4)
    
    def add_student(self, student):
        """Add a new student"""
        if self.get_student_by_id(student.student_id):
            return False, "Student ID already exists"
        self.students.append(student)
        self.save_students()
        return True, "Student added successfully"
    
    def update_student(self, student_id, updated_student):
        """Update existing student"""
        for i, student in enumerate(self.students):
            if student.student_id == student_id:
                self.students[i] = updated_student
                self.save_students()
                return True, "Student updated successfully"
        return False, "Student not found"
    
    def delete_student(self, student_id):
        """Delete a student"""
        for i, student in enumerate(self.students):
            if student.student_id == student_id:
                self.students.pop(i)
                self.save_students()
                return True, "Student deleted successfully"
        return False, "Student not found"
    
    def get_all_students(self):
        """Get all students"""
        return self.students
    
    def get_student_by_id(self, student_id):
        """Get student by ID"""
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None
    
    def search_students(self, query):
        """Search students by name or ID"""
        query = query.lower()
        results = [s for s in self.students if 
                   query in s.name.lower() or 
                   query in s.student_id.lower()]
        return results
    
    def filter_by_grade(self, grade):
        """Filter students by grade"""
        return [s for s in self.students if s.grade == grade]
    
    def filter_by_age_range(self, min_age, max_age):
        """Filter students by age range"""
        return [s for s in self.students if min_age <= s.age <= max_age]
    
    def filter_by_performance(self, performance):
        """Filter students by performance"""
        return [s for s in self.students if s.performance == performance]
    
    def get_statistics(self):
        """Get student statistics"""
        if not self.students:
            return {}
        
        total = len(self.students)
        avg_age = sum(s.age for s in self.students) / total
        
        grade_counts = {}
        for s in self.students:
            grade_counts[s.grade] = grade_counts.get(s.grade, 0) + 1
        
        performance_counts = {}
        for s in self.students:
            performance_counts[s.performance] = performance_counts.get(s.performance, 0) + 1
        
        return {
            'total': total,
            'average_age': round(avg_age, 2),
            'grade_distribution': grade_counts,
            'performance_distribution': performance_counts
        }