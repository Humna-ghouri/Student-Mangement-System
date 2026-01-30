import streamlit as st
import pandas as pd
from models.student import Student
from services.student_manager import StudentManager
from utils.validators import (
    validate_name, validate_age, validate_grade, 
    validate_email, validate_performance
)

def run_student_ui():
    """Main UI function for student management"""
    st.title("🎓 Student Management System")
    
    # Initialize session state
    if 'manager' not in st.session_state:
        st.session_state.manager = StudentManager()
    
    manager = st.session_state.manager
    
    # Sidebar menu
    st.sidebar.title("Navigation")
    menu = st.sidebar.radio("Select Option", 
                            ["Add Student", "View All Students", 
                             "Search & Filter", "Update Student", 
                             "Delete Student", "Statistics"])
    
    # Add Student
    if menu == "Add Student":
        st.header("➕ Add New Student")
        
        with st.form("add_student_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                student_id = st.text_input("Student ID *")
                name = st.text_input("Name *")
                age = st.number_input("Age *", min_value=5, max_value=100, value=18)
            
            with col2:
                grade = st.selectbox("Grade *", ['A', 'B', 'C', 'D', 'F'])
                email = st.text_input("Email *")
                performance = st.selectbox("Performance", 
                                          ['Excellent', 'Good', 'Average', 'Poor'])
            
            submitted = st.form_submit_button("Add Student")
            
            if submitted:
                # Validation
                errors = []
                
                if not student_id:
                    errors.append("Student ID is required")
                
                valid, msg = validate_name(name)
                if not valid:
                    errors.append(msg)
                
                valid, msg = validate_age(age)
                if not valid:
                    errors.append(msg)
                
                valid, msg = validate_grade(grade)
                if not valid:
                    errors.append(msg)
                
                valid, msg = validate_email(email)
                if not valid:
                    errors.append(msg)
                
                valid, msg = validate_performance(performance)
                if not valid:
                    errors.append(msg)
                
                if errors:
                    for error in errors:
                        st.error(error)
                else:
                    student = Student(student_id, name, age, grade, email, performance)
                    success, message = manager.add_student(student)
                    
                    if success:
                        st.success(message)
                    else:
                        st.error(message)
    
    # View All Students
    elif menu == "View All Students":
        st.header("📋 All Students")
        
        students = manager.get_all_students()
        
        if not students:
            st.info("No students found. Add some students first!")
        else:
            df = pd.DataFrame([s.to_dict() for s in students])
            st.dataframe(df, use_container_width=True)
            
            st.success(f"Total Students: {len(students)}")
    
    # Search & Filter
    elif menu == "Search & Filter":
        st.header("🔍 Search & Filter Students")
        
        tab1, tab2, tab3, tab4 = st.tabs(["Search", "Filter by Grade", 
                                           "Filter by Age", "Filter by Performance"])
        
        with tab1:
            search_query = st.text_input("Search by Name or ID")
            if search_query:
                results = manager.search_students(search_query)
                if results:
                    df = pd.DataFrame([s.to_dict() for s in results])
                    st.dataframe(df, use_container_width=True)
                else:
                    st.warning("No students found")
        
        with tab2:
            grade_filter = st.selectbox("Select Grade", ['A', 'B', 'C', 'D', 'F'])
            if st.button("Filter by Grade"):
                results = manager.filter_by_grade(grade_filter)
                if results:
                    df = pd.DataFrame([s.to_dict() for s in results])
                    st.dataframe(df, use_container_width=True)
                else:
                    st.warning("No students found")
        
        with tab3:
            col1, col2 = st.columns(2)
            with col1:
                min_age = st.number_input("Min Age", min_value=5, max_value=100, value=10)
            with col2:
                max_age = st.number_input("Max Age", min_value=5, max_value=100, value=25)
            
            if st.button("Filter by Age"):
                results = manager.filter_by_age_range(min_age, max_age)
                if results:
                    df = pd.DataFrame([s.to_dict() for s in results])
                    st.dataframe(df, use_container_width=True)
                else:
                    st.warning("No students found")
        
        with tab4:
            perf_filter = st.selectbox("Select Performance", 
                                      ['Excellent', 'Good', 'Average', 'Poor'])
            if st.button("Filter by Performance"):
                results = manager.filter_by_performance(perf_filter)
                if results:
                    df = pd.DataFrame([s.to_dict() for s in results])
                    st.dataframe(df, use_container_width=True)
                else:
                    st.warning("No students found")
    
    # Update Student
    elif menu == "Update Student":
        st.header("✏️ Update Student")
        
        students = manager.get_all_students()
        
        if not students:
            st.info("No students available to update")
        else:
            student_ids = [s.student_id for s in students]
            selected_id = st.selectbox("Select Student ID", student_ids)
            
            student = manager.get_student_by_id(selected_id)
            
            if student:
                with st.form("update_student_form"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        new_name = st.text_input("Name", value=student.name)
                        new_age = st.number_input("Age", min_value=5, max_value=100, 
                                                 value=student.age)
                    
                    with col2:
                        new_grade = st.selectbox("Grade", ['A', 'B', 'C', 'D', 'F'],
                                                index=['A', 'B', 'C', 'D', 'F'].index(student.grade))
                        new_email = st.text_input("Email", value=student.email)
                    
                    new_performance = st.selectbox("Performance", 
                                                  ['Excellent', 'Good', 'Average', 'Poor'],
                                                  index=['Excellent', 'Good', 'Average', 'Poor'].index(student.performance))
                    
                    submitted = st.form_submit_button("Update Student")
                    
                    if submitted:
                        errors = []
                        
                        valid, msg = validate_name(new_name)
                        if not valid:
                            errors.append(msg)
                        
                        valid, msg = validate_age(new_age)
                        if not valid:
                            errors.append(msg)
                        
                        valid, msg = validate_email(new_email)
                        if not valid:
                            errors.append(msg)
                        
                        if errors:
                            for error in errors:
                                st.error(error)
                        else:
                            updated_student = Student(selected_id, new_name, new_age, 
                                                     new_grade, new_email, new_performance)
                            success, message = manager.update_student(selected_id, updated_student)
                            
                            if success:
                                st.success(message)
                            else:
                                st.error(message)
    
    # Delete Student
    elif menu == "Delete Student":
        st.header("🗑️ Delete Student")
        
        students = manager.get_all_students()
        
        if not students:
            st.info("No students available to delete")
        else:
            student_ids = [s.student_id for s in students]
            selected_id = st.selectbox("Select Student ID to Delete", student_ids)
            
            student = manager.get_student_by_id(selected_id)
            
            if student:
                st.warning(f"Are you sure you want to delete: {student.name} (ID: {student.student_id})?")
                
                if st.button("Confirm Delete", type="primary"):
                    success, message = manager.delete_student(selected_id)
                    
                    if success:
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
    
    # Statistics
    elif menu == "Statistics":
        st.header("📊 Student Statistics")
        
        stats = manager.get_statistics()
        
        if not stats:
            st.info("No data available for statistics")
        else:
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Total Students", stats['total'])
                st.metric("Average Age", stats['average_age'])
            
            with col2:
                st.subheader("Grade Distribution")
                st.bar_chart(stats['grade_distribution'])
            
            st.subheader("Performance Distribution")
            st.bar_chart(stats['performance_distribution'])