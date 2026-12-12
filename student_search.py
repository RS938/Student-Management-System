# Student Search Feature
# LO4 Student Management System

def search_student(df, student_id):

    # Check whether StudentID exists
    if "StudentID" not in df.columns:
        print("StudentID column not found!")
        return

    # Search for the student
    result = df[
        df["StudentID"].astype(str) == str(student_id)
    ]

    # Display the result
    if result.empty:
        print("Student not found!")
    else:
        print("Student record found:")
        print(result.to_string(index=False))

    return result
