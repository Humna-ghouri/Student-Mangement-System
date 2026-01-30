"""
Student Management System - Main Application
A Streamlit-based web application for managing student information.
"""

import streamlit as st
import pandas as pd
from models.student import Student
from services.student_manager import StudentManager
from utils.validators import (
    validate_name, validate_age, validate_grade, 
    validate_email, validate_performance
)


def apply_custom_styling():
    """Apply custom CSS styling for a fancy UI with dark theme"""
    st.markdown("""
    <style>
        /* Dark theme with black background */
        :root {
            --primary-color: #6366f1;
            --secondary-color: #8b5cf6;
            --success-color: #10b981;
            --danger-color: #ef4444;
            --warning-color: #f59e0b;
        }
        
        /* Page background - dark black */
        .stApp {
            background-color: #0f0f1e;
            color: #ffffff;
        }
        
        /* Main container styling */
        .main {
            background-color: #1a1a2e;
            border-radius: 15px;
            padding: 2rem;
        }
        
        /* Headers */
        h1 {
            color: #ffffff;
            font-weight: 700;
            text-shadow: 2px 2px 8px rgba(99, 102, 241, 0.3);
            margin-bottom: 1.5rem;
        }
        
        h2 {
            color: #e0e0ff;
            font-weight: 600;
            border-bottom: 3px solid #6366f1;
            padding-bottom: 0.5rem;
            margin-top: 1.5rem;
        }
        
        h3 {
            color: #d0d0ff;
            font-weight: 600;
        }
        
        /* Text colors */
        p, div, label, span {
            color: #e0e0e0;
        }
        
        /* Metric styling */
        [data-testid="metric-container"] {
            background: linear-gradient(135deg, #1e1e3f 0%, #2d1b3d 100%);
            border: 1px solid #6366f1;
            padding: 1.5rem;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(99, 102, 241, 0.2);
            transition: transform 0.3s ease;
        }
        
        [data-testid="metric-container"]:hover {
            transform: translateY(-5px);
            box-shadow: 0 6px 20px rgba(99, 102, 241, 0.4);
        }
        
        /* Button styling */
        .stButton>button {
            background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 0.75rem 1.5rem;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(99, 102, 241, 0.6);
            background: linear-gradient(135deg, #7c7cff 0%, #9d6dd6 100%);
        }
        
        /* Form styling */
        .stForm {
            background: linear-gradient(135deg, #1e1e3f 0%, #2a1a3a 100%);
            padding: 2rem;
            border-radius: 12px;
            border: 2px solid #6366f1;
            box-shadow: 0 4px 20px rgba(99, 102, 241, 0.2);
        }
        
        /* Input styling */
        .stTextInput>div>div>input,
        .stNumberInput>div>div>input,
        .stSelectbox>div>div>select {
            background-color: #0f0f1e;
            color: #ffffff;
            border-radius: 8px;
            border: 2px solid #6366f1;
            padding: 0.75rem;
            font-weight: 500;
        }
        
        .stTextInput>div>div>input:focus,
        .stNumberInput>div>div>input:focus,
        .stSelectbox>div>div>select:focus {
            border-color: #8b5cf6 !important;
            box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.3);
        }
        
        .stSelectbox>div>div>select {
            background-color: #0f0f1e;
        }
        
        /* Placeholder text */
        .stTextInput>div>div>input::placeholder {
            color: #a0a0c0;
        }
        
        /* Success/Error messages */
        .stSuccess {
            background-color: rgba(16, 185, 129, 0.15);
            border-radius: 8px;
            border-left: 4px solid #10b981;
            padding: 1rem;
            color: #86efac;
        }
        
        .stError {
            background-color: rgba(239, 68, 68, 0.15);
            border-radius: 8px;
            border-left: 4px solid #ef4444;
            padding: 1rem;
            color: #fca5a5;
        }
        
        .stInfo {
            background-color: rgba(59, 130, 246, 0.15);
            border-radius: 8px;
            border-left: 4px solid #3b82f6;
            padding: 1rem;
            color: #93c5fd;
        }
        
        .stWarning {
            background-color: rgba(245, 158, 11, 0.15);
            border-radius: 8px;
            border-left: 4px solid #f59e0b;
            padding: 1rem;
            color: #fcd34d;
        }
        
        /* Dataframe styling */
        .stDataFrame {
            border-radius: 8px;
            border: 2px solid #6366f1;
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.2);
        }
        
        /* Sidebar styling */
        .sidebar .sidebar-content {
            background: #1a1a2e;
            border-right: 2px solid #6366f1;
        }
        
        section[data-testid="stSidebar"] {
            background-color: #1a1a2e;
            border-right: 2px solid #6366f1;
        }
        
        section[data-testid="stSidebar"] > div {
            background-color: #1a1a2e;
        }
        
        /* Radio button styling */
        .stRadio > label {
            font-weight: 600;
            color: #e0e0ff;
        }
        
        .stRadio > div > label {
            background-color: transparent;
            border: 2px solid #6366f1;
            border-radius: 8px;
            padding: 0.75rem 1rem;
            margin: 0.5rem;
            transition: all 0.3s ease;
        }
        
        .stRadio > div > label:hover {
            background-color: rgba(99, 102, 241, 0.1);
            border-color: #8b5cf6;
        }
        
        /* Horizontal line */
        hr {
            border: 0;
            height: 2px;
            background: linear-gradient(to right, #6366f1, #8b5cf6, #6366f1);
            margin: 2rem 0;
        }
        
        /* Chart styling */
        .stPlotlyChart, .stAltChart {
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.2);
            background-color: #1a1a2e;
        }
        
        /* Columns text */
        [data-testid="column"] {
            background-color: transparent;
        }
        
        /* Selectbox dropdown options background */
        div[role="listbox"] {
            background-color: #1a1a2e;
        }
        
        div[role="option"] {
            color: #e0e0e0;
        }
        
        /* Metric label and value colors */
        .metric-label {
            color: #a0a0c0;
        }
        
        .metric-value {
            color: #ffffff;
        }
    </style>
    """, unsafe_allow_html=True)


def initialize_session_state():
    """Initialize Streamlit session state"""
    if 'manager' not in st.session_state:
        st.session_state.manager = StudentManager()


def add_student_section():
    """Handle adding new students"""
    st.header("➕ Add New Student")
    
    with st.form("add_student_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 👤 Personal Information")
            student_id = st.text_input("📌 Student ID *", placeholder="Enter unique student ID")
            name = st.text_input("👨‍🎓 Name *", placeholder="Enter full name")
            age = st.number_input("🎂 Age *", min_value=5, max_value=100, value=18)
        
        with col2:
            st.markdown("#### 📚 Academic Information")
            grade = st.selectbox("🏆 Grade *", ['A', 'B', 'C', 'D', 'F'])
            email = st.text_input("📧 Email *", placeholder="Enter email address")
            performance = st.selectbox("⭐ Performance", 
                                      ['Excellent', 'Good', 'Average', 'Poor'])
        
        st.markdown("---")
        col_submit, col_space = st.columns([1, 4])
        
        with col_submit:
            submitted = st.form_submit_button("✨ Add Student", use_container_width=True)
        
        if submitted:
            # Validation
            errors = []
            
            if not student_id:
                errors.append("❌ Student ID is required")
            
            valid, msg = validate_name(name)
            if not valid:
                errors.append(f"❌ {msg}")
            
            valid, msg = validate_age(age)
            if not valid:
                errors.append(f"❌ {msg}")
            
            valid, msg = validate_grade(grade)
            if not valid:
                errors.append(f"❌ {msg}")
            
            valid, msg = validate_email(email)
            if not valid:
                errors.append(f"❌ {msg}")
            
            valid, msg = validate_performance(performance)
            if not valid:
                errors.append(f"❌ {msg}")
            
            if errors:
                for error in errors:
                    st.error(error)
            else:
                student = Student(student_id, name, age, grade, email, performance)
                success, message = st.session_state.manager.add_student(student)
                
                if success:
                    st.balloons()
                    st.success(f"🎉 {message}")
                    st.rerun()
                else:
                    st.error(f"⚠️ {message}")


def view_all_students_section():
    """Display all students"""
    st.header("📋 All Students")
    
    students = st.session_state.manager.get_all_students()
    
    if not students:
        st.info("📌 No students found. Add some students first!")
    else:
        # Display metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("📊 Total Students", len(students))
        
        with col2:
            st.metric("👥 Active Records", len(students))
        
        with col3:
            avg_age = sum(s.age for s in students) / len(students)
            st.metric("📈 Avg Age", f"{avg_age:.1f}")
        
        with col4:
            st.metric("🏆 Records", f"{len(students)}")
        
        st.markdown("---")
        
        # Display table with styling
        df = pd.DataFrame([s.to_dict() for s in students])
        
        # Color code the grades
        def grade_color(val):
            if val == 'A':
                return 'background-color: #d4edda; color: #155724'
            elif val == 'B':
                return 'background-color: #cfe2ff; color: #084298'
            elif val == 'C':
                return 'background-color: #fff3cd; color: #856404'
            elif val in ['D', 'F']:
                return 'background-color: #f8d7da; color: #842029'
            return ''
        
        styled_df = df.style.map(lambda x: grade_color(x) if isinstance(x, str) and len(x) == 1 else '')
        st.dataframe(styled_df, use_container_width=True)
        
        st.success(f"✅ Displaying {len(students)} student(s)")


def search_filter_section():
    """Handle search and filtering"""
    st.header("🔍 Search & Filter Students")
    
    search_type = st.radio("Select search type:", 
                          ["🔎 Search by Name/ID", "🏆 Filter by Grade", 
                           "🎂 Filter by Age Range", "⭐ Filter by Performance"],
                          horizontal=True)
    
    students = []
    
    if search_type == "🔎 Search by Name/ID":
        query = st.text_input("Enter student name or ID:", placeholder="Type here...")
        if query:
            students = st.session_state.manager.search_students(query)
    
    elif search_type == "🏆 Filter by Grade":
        grade = st.selectbox("Select Grade:", ['A', 'B', 'C', 'D', 'F'])
        students = st.session_state.manager.filter_by_grade(grade)
    
    elif search_type == "🎂 Filter by Age Range":
        col1, col2 = st.columns(2)
        with col1:
            min_age = st.number_input("Minimum Age:", min_value=5, value=5)
        with col2:
            max_age = st.number_input("Maximum Age:", min_value=5, value=25)
        
        students = st.session_state.manager.filter_by_age_range(min_age, max_age)
    
    elif search_type == "⭐ Filter by Performance":
        performance = st.selectbox("Select Performance:", 
                                  ['Excellent', 'Good', 'Average', 'Poor'])
        students = st.session_state.manager.filter_by_performance(performance)
    
    st.markdown("---")
    
    if students:
        df = pd.DataFrame([s.to_dict() for s in students])
        st.dataframe(df, use_container_width=True)
        st.success(f"🎯 Found {len(students)} student(s)")
    else:
        st.info("🔍 No students found matching your criteria")


def update_student_section():
    """Handle updating existing students"""
    st.header("✏️ Update Student")
    
    students = st.session_state.manager.get_all_students()
    
    if not students:
        st.info("📌 No students found. Add some students first!")
        return
    
    # Select student to update
    student_options = {s.name: s.student_id for s in students}
    selected_name = st.selectbox("👤 Select Student to Update:", list(student_options.keys()))
    selected_id = student_options[selected_name]
    student = st.session_state.manager.get_student_by_id(selected_id)
    
    if student:
        st.info(f"📝 Editing: {student.name} (ID: {student.student_id})")
        
        with st.form("update_student_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 👤 Personal Information")
                name = st.text_input("👨‍🎓 Name *", value=student.name)
                age = st.number_input("🎂 Age *", min_value=5, max_value=100, value=student.age)
                grade = st.selectbox("🏆 Grade *", ['A', 'B', 'C', 'D', 'F'], 
                                    index=['A', 'B', 'C', 'D', 'F'].index(student.grade))
            
            with col2:
                st.markdown("#### 📚 Academic Information")
                email = st.text_input("📧 Email *", value=student.email)
                performance = st.selectbox("⭐ Performance", 
                                          ['Excellent', 'Good', 'Average', 'Poor'],
                                          index=['Excellent', 'Good', 'Average', 'Poor'].index(student.performance))
            
            st.markdown("---")
            col_submit, col_space = st.columns([1, 4])
            
            with col_submit:
                submitted = st.form_submit_button("💾 Update Student", use_container_width=True)
            
            if submitted:
                # Validation
                errors = []
                
                valid, msg = validate_name(name)
                if not valid:
                    errors.append(f"❌ {msg}")
                
                valid, msg = validate_age(age)
                if not valid:
                    errors.append(f"❌ {msg}")
                
                valid, msg = validate_grade(grade)
                if not valid:
                    errors.append(f"❌ {msg}")
                
                valid, msg = validate_email(email)
                if not valid:
                    errors.append(f"❌ {msg}")
                
                valid, msg = validate_performance(performance)
                if not valid:
                    errors.append(f"❌ {msg}")
                
                if errors:
                    for error in errors:
                        st.error(error)
                else:
                    updated_student = Student(selected_id, name, age, grade, email, performance)
                    success, message = st.session_state.manager.update_student(selected_id, updated_student)
                    
                    if success:
                        st.balloons()
                        st.success(f"✅ {message}")
                        st.rerun()
                    else:
                        st.error(f"⚠️ {message}")


def delete_student_section():
    """Handle deleting students"""
    st.header("🗑️ Delete Student")
    
    students = st.session_state.manager.get_all_students()
    
    if not students:
        st.info("📌 No students found. Add some students first!")
        return
    
    student_options = {s.name: s.student_id for s in students}
    selected_name = st.selectbox("👤 Select Student to Delete:", list(student_options.keys()))
    selected_id = student_options[selected_name]
    
    selected_student = st.session_state.manager.get_student_by_id(selected_id)
    
    if selected_student:
        st.warning(f"⚠️ You are about to delete: **{selected_student.name}** (ID: {selected_student.student_id})")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🗑️ Confirm Delete", type="secondary", use_container_width=True):
                success, message = st.session_state.manager.delete_student(selected_id)
                
                if success:
                    st.success(f"✅ {message}")
                    st.rerun()
                else:
                    st.error(f"❌ {message}")
        
        with col2:
            st.button("❌ Cancel", use_container_width=True)


def statistics_section():
    """Display student statistics"""
    st.header("📊 Student Statistics")
    
    students = st.session_state.manager.get_all_students()
    
    if not students:
        st.info("📌 No students found. Add some students first!")
        return
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("👥 Total Students", len(students), "📈")
    
    with col2:
        avg_age = sum(s.age for s in students) / len(students)
        st.metric("🎂 Average Age", f"{avg_age:.1f}", "years")
    
    with col3:
        grades = [s.grade for s in students]
        most_common_grade = max(set(grades), key=grades.count)
        st.metric("🏆 Top Grade", most_common_grade, "most common")
    
    with col4:
        excellent_count = len([s for s in students if s.performance == 'Excellent'])
        st.metric("⭐ Excellent", excellent_count, "students")
    
    st.markdown("---")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Grade Distribution")
        grade_counts = {}
        for s in students:
            grade_counts[s.grade] = grade_counts.get(s.grade, 0) + 1
        
        grade_df = pd.DataFrame(list(grade_counts.items()), columns=['Grade', 'Count'])
        st.bar_chart(grade_df.set_index('Grade'), use_container_width=True)
    
    with col2:
        st.subheader("⭐ Performance Distribution")
        performance_counts = {}
        for s in students:
            performance_counts[s.performance] = performance_counts.get(s.performance, 0) + 1
        
        perf_df = pd.DataFrame(list(performance_counts.items()), columns=['Performance', 'Count'])
        st.bar_chart(perf_df.set_index('Performance'), use_container_width=True)
    
    st.markdown("---")
    
    # Age statistics
    st.subheader("🎂 Age Statistics")
    age_col1, age_col2, age_col3, age_col4 = st.columns(4)
    
    with age_col1:
        st.metric("Minimum Age", min(s.age for s in students), "years")
    
    with age_col2:
        st.metric("Maximum Age", max(s.age for s in students), "years")
    
    with age_col3:
        avg_age = sum(s.age for s in students) / len(students)
        st.metric("Average Age", f"{avg_age:.1f}", "years")
    
    with age_col4:
        age_range = max(s.age for s in students) - min(s.age for s in students)
        st.metric("Age Range", age_range, "years")


def main():
    """Main application function"""
    # Page configuration
    st.set_page_config(
        page_title="Student Management System",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    initialize_session_state()
    
    # Apply custom styling
    apply_custom_styling()
    
    # Main title with animation
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%); border-radius: 15px; color: white; margin-bottom: 2rem; border: 2px solid #6366f1; box-shadow: 0 8px 25px rgba(99, 102, 241, 0.3);">
        <h1 style="margin: 0; font-size: 3em; color: #ffffff;">🎓 Student Management System</h1>
        <p style="margin: 0.5rem 0 0 0; font-size: 1.2em; opacity: 0.95; color: #f0f0ff;">Manage your students efficiently</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar menu
    st.sidebar.title("📍 Navigation")
    st.sidebar.markdown("---")
    
    menu = st.sidebar.radio(
        "Select Option", 
        ["➕ Add Student", "📋 View All Students", "🔍 Search & Filter", 
         "✏️ Update Student", "🗑️ Delete Student", "📊 Statistics"],
        label_visibility="collapsed"
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    <div style="text-align: center; padding: 1rem; color: #a0a0c0;">
        <p style="font-size: 0.9em; color: #e0e0ff;"><strong>📚 Student Manager</strong></p>
        <p style="font-size: 0.85em; opacity: 0.7; color: #a0a0c0;">© 2026 | Built with Streamlit</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Route to appropriate section
    if menu == "➕ Add Student":
        add_student_section()
    elif menu == "📋 View All Students":
        view_all_students_section()
    elif menu == "🔍 Search & Filter":
        search_filter_section()
    elif menu == "✏️ Update Student":
        update_student_section()
    elif menu == "🗑️ Delete Student":
        delete_student_section()
    elif menu == "📊 Statistics":
        statistics_section()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem; background: linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(139, 92, 246, 0.15) 100%); border-radius: 8px; margin-top: 2rem; border: 1px solid #6366f1;">
        <p style="margin: 0; color: #d0d0ff; font-size: 0.9em;">
            💡 <strong>Tip:</strong> Use the sidebar to navigate between different sections
        </p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
