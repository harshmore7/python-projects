"""
Student Management System
A comprehensive system to manage student records, fees, and course enrollment
"""

students = {
    101: {
        'name': 'Harsh More',
        'course': 'AWS',
        'course_fees': 40000,
        'paid_fees': 30000,
        'pending_fees': 10000
    }
}

course_fees = {
    'AWS': 40000,
    'Data Science': 80000,
    'Web Development': 50000,
    'Java FullStack': 45000,
    'Testing': 30000
}


def add_student():
    """Add a new student to the system"""
    print("\n" + "="*50)
    print(" ADD NEW STUDENT ".center(50))
    print("="*50)
    
    name = input("Enter Student's Name: ").strip()
    if not name:
        print("❌ Name cannot be empty!")
        return
    
    # Display available courses
    courses = list(course_fees.keys())
    print("\n📚 Available Courses:")
    print("-"*30)
    for i, course in enumerate(courses, 1):
        print(f"{i}. {course} - ₹{course_fees[course]:,}")
    
    try:
        chosen_course_index = int(input("\nSelect Course Number: "))
        if chosen_course_index < 1 or chosen_course_index > len(courses):
            print("❌ Invalid course selection!")
            return
    except ValueError:
        print("❌ Please enter a valid number!")
        return
    
    course = courses[chosen_course_index - 1]
    fees = course_fees[course]
    print(f"\n✅ Selected: {course}")
    print(f"Base Fees: ₹{fees:,}")
    
    # Calculate discount
    try:
        discount = float(input("Enter Discount % (0 for no discount): "))
        if discount < 0 or discount > 100:
            print("❌ Invalid discount percentage!")
            return
    except ValueError:
        print("❌ Please enter a valid number!")
        return
    
    total_fees = fees - (fees * discount / 100)
    print(f"Fees after {discount}% discount: ₹{total_fees:,.2f}")
    
    # Get paid fees
    try:
        paid_fees = float(input("Enter Paid Fees: ₹"))
        if paid_fees < 0:
            print("❌ Paid fees cannot be negative!")
            return
        if paid_fees > total_fees:
            print("❌ Paid fees cannot exceed total fees!")
            return
    except ValueError:
        print("❌ Please enter a valid amount!")
        return
    
    pending_fees = total_fees - paid_fees
    
    # Generate student ID
    if students:
        student_id = max(students.keys()) + 1
    else:
        student_id = 101
    
    # Add student to database
    students[student_id] = {
        'name': name,
        'course': course,
        'course_fees': total_fees,
        'paid_fees': paid_fees,
        'pending_fees': pending_fees
    }
    
    print("\n" + "="*50)
    print(f"✅ Student added successfully with ID: {student_id}")
    print(f"Total Fees: ₹{total_fees:,.2f}")
    print(f"Paid Fees: ₹{paid_fees:,.2f}")
    print(f"Pending Fees: ₹{pending_fees:,.2f}")
    print("="*50)


def display_students():
    """Display all students in a formatted table"""
    if not students:
        print("\n⚠️  No students found in the database!")
        return
    
    print("\n" + "="*110)
    print(" STUDENT RECORDS ".center(110))
    print("="*110)
    print(f"|{'ID':^10}|{'Student Name':^20}|{'Course':^20}|{'Total Fees':^15}|{'Paid Fees':^15}|{'Pending Fees':^15}|")
    print("-"*110)
    
    for std_id, info in students.items():
        print(f"|{std_id:^10}|{info['name']:^20}|{info['course']:^20}|"
              f"₹{info['course_fees']:>13,.0f}|₹{info['paid_fees']:>13,.0f}|"
              f"₹{info['pending_fees']:>13,.0f}|")
    print("="*110)
    
    # Display summary
    total_pending = sum(s['pending_fees'] for s in students.values())
    total_paid = sum(s['paid_fees'] for s in students.values())
    print(f"\n📊 Summary: Total Students: {len(students)} | "
          f"Total Collected: ₹{total_paid:,.0f} | "
          f"Total Pending: ₹{total_pending:,.0f}")


def update_student():
    """Update student information"""
    if not students:
        print("\n⚠️  No students found in the database!")
        return
    
    print("\n" + "="*50)
    print(" UPDATE STUDENT ".center(50))
    print("="*50)
    
    # Show current students
    print("\nCurrent Students:")
    for std_id, info in students.items():
        print(f"ID: {std_id} - {info['name']} ({info['course']})")
    
    try:
        student_id = int(input("\nEnter Student ID to update: "))
        if student_id not in students:
            print("❌ Student ID not found!")
            return
    except ValueError:
        print("❌ Please enter a valid ID!")
        return
    
    student = students[student_id]
    print(f"\nUpdating: {student['name']}")
    print("\nWhat would you like to update?")
    print("1. Name")
    print("2. Course")
    print("3. Add Payment")
    print("4. Cancel")
    
    try:
        update_choice = int(input("Select option: "))
    except ValueError:
        print("❌ Invalid choice!")
        return
    
    if update_choice == 1:
        new_name = input("Enter new name: ").strip()
        if new_name:
            student['name'] = new_name
            print(f"✅ Name updated to: {new_name}")
    
    elif update_choice == 2:
        courses = list(course_fees.keys())
        print("\nAvailable Courses:")
        for i, course in enumerate(courses, 1):
            print(f"{i}. {course}")
        
        try:
            course_index = int(input("Select new course: "))
            if 1 <= course_index <= len(courses):
                new_course = courses[course_index - 1]
                new_fees = course_fees[new_course]
                
                # Ask for discount
                discount = float(input("Enter discount % (0 for no discount): "))
                new_total = new_fees - (new_fees * discount / 100)
                
                student['course'] = new_course
                student['course_fees'] = new_total
                student['pending_fees'] = new_total - student['paid_fees']
                
                print(f"✅ Course updated to: {new_course}")
                print(f"New total fees: ₹{new_total:,.2f}")
                print(f"Updated pending fees: ₹{student['pending_fees']:,.2f}")
        except (ValueError, IndexError):
            print("❌ Invalid selection!")
    
    elif update_choice == 3:
        print(f"Current Pending Fees: ₹{student['pending_fees']:,.2f}")
        try:
            payment = float(input("Enter payment amount: ₹"))
            if payment < 0:
                print("❌ Payment cannot be negative!")
                return
            if payment > student['pending_fees']:
                print("❌ Payment exceeds pending amount!")
                return
            
            student['paid_fees'] += payment
            student['pending_fees'] -= payment
            print(f"✅ Payment recorded: ₹{payment:,.2f}")
            print(f"Updated Pending Fees: ₹{student['pending_fees']:,.2f}")
        except ValueError:
            print("❌ Invalid amount!")
    
    elif update_choice == 4:
        print("Update cancelled.")
    else:
        print("❌ Invalid choice!")


def delete_student():
    """Delete a student from the system"""
    if not students:
        print("\n⚠️ No students found in the database!")
        return
    
    print("\n" + "="*50)
    print(" DELETE STUDENT ".center(50))
    print("="*50)
    
    # Show current students
    print("\nCurrent Students:")
    for std_id, info in students.items():
        print(f"ID: {std_id} - {info['name']} ({info['course']})")
    
    try:
        student_id = int(input("\nEnter Student ID to delete: "))
        if student_id not in students:
            print("❌ Student ID not found!")
            return
    except ValueError:
        print("❌ Please enter a valid ID!")
        return
    
    student_name = students[student_id]['name']
    confirm = input(f"⚠️  Are you sure you want to delete {student_name}? (yes/no): ").lower()
    
    if confirm == 'yes':
        del students[student_id]
        print(f"✅ Student {student_name} deleted successfully!")
    else:
        print("Deletion cancelled.")


def filter_students():
    """Filter students based on various criteria"""
    if not students:
        print("\n⚠️  No students found in the database!")
        return
    
    print("\n" + "="*50)
    print(" FILTER STUDENTS ".center(50))
    print("="*50)
    
    print("\nFilter by:")
    print("1. Course")
    print("2. Pending Fees (students with dues)")
    print("3. Fully Paid Students")
    print("4. Cancel")
    
    try:
        filter_choice = int(input("Select filter option: "))
    except ValueError:
        print("❌ Invalid choice!")
        return
    
    filtered_students = {}
    
    if filter_choice == 1:
        courses = list(set(s['course'] for s in students.values()))
        print("\nAvailable Courses:")
        for i, course in enumerate(courses, 1):
            print(f"{i}. {course}")
        
        try:
            course_index = int(input("Select course: "))
            if 1 <= course_index <= len(courses):
                selected_course = courses[course_index - 1]
                filtered_students = {
                    sid: info for sid, info in students.items() 
                    if info['course'] == selected_course
                }
                print(f"\n📚 Students enrolled in {selected_course}:")
        except (ValueError, IndexError):
            print("❌ Invalid selection!")
            return
    
    elif filter_choice == 2:
        filtered_students = {
            sid: info for sid, info in students.items() 
            if info['pending_fees'] > 0
        }
        print("\n💰 Students with pending fees:")
    
    elif filter_choice == 3:
        filtered_students = {
            sid: info for sid, info in students.items() 
            if info['pending_fees'] == 0
        }
        print("\n✅ Fully paid students:")
    
    elif filter_choice == 4:
        print("Filter cancelled.")
        return
    else:
        print("❌ Invalid choice!")
        return
    
    if filtered_students:
        print("-"*80)
        print(f"|{'ID':^10}|{'Name':^20}|{'Course':^20}|{'Pending Fees':^15}|")
        print("-"*80)
        for sid, info in filtered_students.items():
            print(f"|{sid:^10}|{info['name']:^20}|{info['course']:^20}|₹{info['pending_fees']:>13,.0f}|")
        print("-"*80)
        print(f"Total: {len(filtered_students)} student(s)")
    else:
        print("No students match the selected filter.")


def main():
    """Main function to run the Student Management System"""
    print("\n" + "="*60)
    print(" WELCOME TO STUDENT MANAGEMENT SYSTEM ".center(60))
    print("="*60)
    
    while True:
        print("\n" + "="*40)
        print(" MAIN MENU ".center(40))
        print("="*40)
        print("""
        1. 📝 Add Student Data
        2. 📋 Display Student Data
        3. ✏️  Update Student Data
        4. 🗑️  Delete Student Data
        5. 🔍 Filter Student Data
        6. 🚪 Log Out
        """)
        print("="*40)
        
        try:
            choice = int(input("Enter Your Choice (1-6): "))
        except ValueError:
            print("❌ Please enter a valid number!")
            continue
        
        if choice == 1:
            add_student()
        elif choice == 2:
            display_students()
        elif choice == 3:
            update_student()
        elif choice == 4:
            delete_student()
        elif choice == 5:
            filter_students()
        elif choice == 6:
            print("\n" + "="*40)
            print(" Thank you for using SMS! ".center(40))
            print(" Goodbye! ".center(40))
            print("="*40)
            break
        else:
            print("❌ Invalid choice! Please select 1-6.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()