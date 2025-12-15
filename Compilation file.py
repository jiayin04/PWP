import datetime

# Admin function (Kok Jia Yin, TP071062)
def register_tutor():
    try:
        # Prompt the user for input
        tutor_name = input("Enter tutor's name: ")
        level = str(input("Please enter level:"))
        major_subject = str(input("Please enter tutor major teaching subject:"))
        employee_id = input("Please enter tutor's employee ID:")
        email_address = input("Please enter tutor email address:")
        contact_num = input("Please enter tutor contact num (+60 123456789):")
        username = input("Please enter a username:")
        password = input("Please enter a password:")

        with open("tutors.txt", "a") as file:
            file.write(f"{username},{password},{tutor_name},{level},{major_subject},{employee_id},{email_address}, {contact_num}\n")
        print(f"{tutor_name} has been registered as a tutor for {major_subject} subject.")

        file.close()
    except ValueError:
        print("Invalid Value Entered.")
def delete_tutor():
    try:
        tutor_name = input("Enter tutor's name: ")
        level = str(input("Please enter level:"))
        major_subject = str(input("Please enter tutor major teaching subject:"))
        employee_id = input("Please enter tutor's employee ID:")
        username = input("Please enter a username:")
        password = input("Please enter a password:")

        #Read all record from the file
        with open("tutors.txt", "r") as file:
            lines = file.readlines()

        #Create a flag to check if any record is deleted
        deleted = False

        # Write the records back to the file without the one to be deleted
        with open("tutors.txt", "w") as file:
            for line in lines:
                record = line.strip().split(',')
                if (record[0],record[1],record[2], record[3], record[4], record[5]) == \
                (username,password,tutor_name, level, major_subject, employee_id):
                    print(f"{tutor_name} has been removed as a tutor for {major_subject}.")
                    deleted = True
                else:
                    file.write(line)

        # Check if any record is deleted or not
        if not deleted:
            print("Tutor not found. No record deleted.")

        file.close()
    except ValueError:
        print("Invalid Value Entered.")
def register_receptionist():
    try:
        # Prompt the user for input
        username = input("Please enter a username:")
        password = input("Please enter a password:")
        receptionist_name = input("Enter receptionist's name: ")
        age = int(input("Please enter age:"))
        employee_id = input("Please enter receptionist's employee ID:")
        email_address = input("Please enter receptionist's email address:")
        contact_num = input("Please enter receptionist's contact number (+60 123456789):")


        with open("receptionists.txt", "a") as file:
            file.write(f"{username},{password},{receptionist_name},{age},{employee_id},{email_address},{contact_num}\n")
        print(f"{receptionist_name} has been registered as a receptionist.")

        file.close()
    except ValueError:
        print("Invalid Value Entered.")
def delete_receptionist():
    try:
        receptionist_name = input("Enter receptionist's name: ")
        age = int(input("Please enter age:"))
        employee_id = input("Please enter receptionist's employee ID:")
        email_address = input("Please enter receptionist's email address:")
        contact_num = input("Please enter receptionist's contareguct number (+60 123456789):")
        username = input("Please enter a username:")
        password = input("Please enter a password:")

        # Read all records from the file
        with open("receptionists.txt", "r") as file:
            lines = file.readlines()

        # Create a flag to check if any record is deleted
        deleted = False

        # Write the records back to the file without the one to be deleted
        with open("receptionists.txt", "w") as file:
            for line in lines:
                record = line.strip().split(',')
                if (record[0], record[1], record[2], int(record[3]), record[4],record[5],record[6]) == \
                        (username, password,receptionist_name, age, employee_id,email_address,contact_num):
                    print(f"{receptionist_name} has been removed as a receptionist.")
                    deleted = True
                else:
                    file.write(line)

        # Check if any record is deleted or not
        if not deleted:
            print("Receptionist not found. No record deleted.")

        file.close()
    except ValueError:
        print("Invalid Value Entered.")
def monthly_income_report_tutor():
    try:
        with open("tutors.txt", "r") as file:
            lines = file.readlines()
            tutors = [line.strip().split(",") for line in lines]

        tutor_name = input("Enter tutor's name: ")
        employee_id = input("Please enter tutor's employee ID:")

        for tutor in tutors:
            if tutor[2] == tutor_name and tutor[5] == employee_id:
                print("Monthly Income Report for Tutors")
                print("================================")
                print("Tutor Name:", tutor[2])
                print("Level:", tutor[3])
                print("Major Subject:", tutor[4])
                print("Employee ID:", tutor[5])
                print("Tutor Salary: RM 1000")
                break
        else:
            print("Invalid Tutors. Monthly Income Report not available.")

        file.close()
    except FileNotFoundError:
        print("Tutors file not found.")
def monthly_income_report_receptionists():
    try:
        with open("receptionists.txt", "r") as file:
            lines = file.readlines()
            receptionists = [line.strip().split(",") for line in lines]

        receptionist_name = input("Enter receptionist's name: ")
        employee_id = input("Please enter receptionist's employee ID:")

        for receptionist in receptionists:
            if receptionist[2] == receptionist_name and receptionist[4] == employee_id :
                print("Monthly Income Report for Receptionists")
                print("=======================================")
                print("Receptionist Name:", receptionist[2])
                print("Age:", receptionist[3])
                print("Employee ID:", receptionist[4])
                print("Receptionist Salary: RM 800")
                break
        else:
            print("Invalid Receptionist. Monthly Income Report not available.")

        file.close()
    except FileNotFoundError:
        print("Receptionists file not found.")
    except ValueError:
        print("Invalid Value Entered.")
def monthly_income_report_admin():
    try:
        with open("admins.txt", "r") as file:
            lines = file.readlines()
            admins = [line.strip().split(",") for line in lines]

        admin_name = input("Please enter your name: ")
        employee_id = input("Please enter your employee id:")

        for admin in admins:
            if admin[2] == admin_name and admin[4] == employee_id:
                print("Monthly Income Report for Admins")
                print("================================")
                print("Admin Name:", admin[2])
                print("Age:", admin[3])
                print("Employee ID:", admin[4])
                print("Admin Salary: RM 800")
                break
        else:
            print("Invalid Admin. Monthly Income Report not available.")
        file.close()
    except FileNotFoundError:
        print("Admins file not found.")
    except ValueError:
        print("Invalid Value Entered.")
def calculate_monthly_income():
    try:
        #Open student text file
        with open("students.txt", "r") as file:
            lines = file.readlines()

            # Initialize counter for different levels
            lower_form_income = 0
            upper_form_income = 0

            for line in lines:
                student_info = line.strip().split(',')
                username, password, student_name, student_level, month_of_enrollment, contact, subject1, subject2, subject3 = student_info

                num_subjects = 3

                if student_level.strip() == "Form 1":
                    lower_form_income += 150 * num_subjects
                elif student_level.strip() == "Form 2":
                    lower_form_income += 150 * num_subjects
                elif student_level.strip() == "Form 3":
                    lower_form_income += 150 * num_subjects
                elif student_level.strip() == "Form 4":
                    upper_form_income += 200 * num_subjects
                elif student_level.strip() == "Form 5":
                    upper_form_income += 200 * num_subjects
                else:
                    print(f"Invalid level for {student_name}")


            total_income = lower_form_income + upper_form_income

            print("Monthly Income Report for Tuition Center")
            print("=======================================")
            print(f"Total of lower form income:{lower_form_income}")
            print(f"Total of upper form income:{upper_form_income}")

        file.close()

        with open("tutors.txt", "r") as file:
            lines = file.readlines()
            tutors_salary = len(lines) * 1000
            total_income -= tutors_salary

        file.close()

        with open("receptionists.txt", "r") as file:
            lines = file.readlines()
            receptionists_salary = len(lines) * 800
            total_income -= receptionists_salary

        file.close()

        with open("admins.txt", "r") as file:
            lines = file.readlines()
            admins_salary = len(lines) * 800
            total_income -= admins_salary

        file.close()
        return total_income

    except FileNotFoundError:
        print("File not found.")
    except ValueError:
        print("Invalid Value Entered.")

def update_admin_profile(username_to_update):
    #updating receptionist profile
    try:
        with open("admins.txt", "r") as file:
            lines = file.readlines()

        found = False
        updated_lines = []

        for line in lines:
            admins_info = line.strip().split(',')
            username = admins_info[0]

            if username == username_to_update:
                admin_phone = input("Enter new admin's phone number: ")

                admins_info[6] = admin_phone

                updated_line = ','.join(admins_info) + '\n'
                updated_lines.append(updated_line)

                found = True
                print( "The admin's information has been updated.")
            else:
                updated_lines.append(line)

        if not found:
            print("Admin not found with the provided username.")

        with open("admins.txt", "w") as file:
            file.writelines(updated_lines)

        file.close()
    except ValueError:
        print("Invalid Value Entered.")
def register_admin():
    try:
        admin_name = input("Enter admin's name: ")
        admin_id = input("Please enter admin ID: ")
        age = input("Please enter admin age:")
        email_address = input("Please enter admin email address: ")
        contact_num = input("Please enter admin contact num (+60 123456789): ")
        username = input("Please enter a username: ")
        password = input("Please enter a password: ")


        with open("admins.txt", "a") as file:
            file.write(f"{username},{password},{admin_name},{age},{admin_id},{email_address},{contact_num}\n")

        print(f"{admin_name} has been registered as an admin.")

        file.close()
    except ValueError:
        print("Invalid Value Entered.")


def admin_menu():
    while True:
        print("1. Register tutor ")
        print("2. Delete tutor")
        print("3. Register receptionist")
        print("4. Delete receptionist")
        print("5. View monthly income report")
        print("6. Update own profile.")
        print("7. Register admin.")
        print("0. Log out")
        choice = input("Enter your choice (1/2/3/4/5/6/7) or 0 to log out: ")

        if choice == '1':
            register_tutor()
        elif choice == '2':
            delete_tutor()
        elif choice == '3':
            register_receptionist()
        elif choice == '4':
            delete_receptionist()
        elif choice == '5':
            print("Options for Monthly Income Report")
            print("1. Tutors")
            print("2. Receptionists")
            print("3. Admins")
            print("4. View monthly income report of tuition centre")

            income_report_choices = None

            while income_report_choices is None:
                try:
                    income_report_choices = int(input("Please enter the number of income report choices:"))
                    if income_report_choices < 1 or income_report_choices > 4:
                        print("Invalid choice. Please enter a number between 1 and 4.")
                        income_report_choices = None

                    if income_report_choices == 1:
                        monthly_income_report_tutor()
                    elif income_report_choices == 2:
                        monthly_income_report_receptionists()
                    elif income_report_choices == 3:
                        monthly_income_report_admin()
                    elif income_report_choices == 4:
                        # View Monthly Income Report for Tuition Center
                        total_income = calculate_monthly_income()
                        print(f"Total Monthly Income: RM {total_income}")
                    else:
                        print("Invalid choices")

                except ValueError:
                    print("Invalid Value.")
        elif choice == '6':
            username_to_update = input("Please enter username:")
            update_admin_profile(username_to_update)
        elif choice == '7':
            register_admin()
        elif choice == "0":
            print("Logging Out.")
            break
        else:
            print("Invalid choice. Please try again.")



# Receptionist function (Khu Zheng Nian, TP071089)
def register_student():
    try:
        #Prompt user for input
        student_name = input("Enter student name: ")
        level = input("Enter student level (eg. Form 1): ")
        month_of_enrollment = input("Month of enrollment:")
        contact = input("Please enter contact number:")
        subjects = []
        username = input("Please enter a username:")
        password = input("Please enter a password:")

        count = 0
        # maximum 3 subjects (question), but recommended to have 3 subjects for each student for better coding
        while count < 3:
            check = input("Enroll Subject? (Y/N): ")
            if check.upper() == "Y":
                subject = input("Subject: ")
                subjects.append(subject)
                count += 1
            else:
                break

        with open("students.txt", "a") as file:
            file.write(f"{username},{password},{student_name},{level},{month_of_enrollment},{contact},{', '.strip().join(subjects)}\n")

        print(f"{student_name} has been registered as a student.")

        file.close()

    except ValueError:
        print("Invalid Value Entered.")
def update_subject_enrollment():
    students_data = [] # store student data as a list inside the txt file

    with open("students.txt", "r") as file:
        lines = file.readlines()

    for line in lines:
        student_info = line.strip().split(',')
        students_data.append(student_info)

    print("Available Students:")
    for idx, student_info in enumerate(students_data, start=1):
        student_name = student_info[2]
        subjects = student_info[6:]
        print(f"{idx}. Name: {student_name}, Subjects: {', '.join(subjects)}")

    while True:
        update_choice = input("Enter the number of the student to update subjects (0 to cancel): ")
        if update_choice == '0':
            print("Update cancelled.")
            return
        elif update_choice.isdigit() and 1 <= int(update_choice) <= len(students_data):
            update_index = int(update_choice) - 1
            student_info = students_data[update_index]

            current_student_name = student_info[2]

            print(f"Current Subjects for {student_info[2]}: {', '.join(student_info[6:])}")

            available_subjects = ["Chinese", "Bahasa Melayu", "English", "Mathematics", "Science"]
            print("Available Subjects:")
            for idx, subject in enumerate(available_subjects, start=1):
                print(f"{idx}. {subject}")

            new_subjects = []
            while len(new_subjects) < 3:
                subject_choice = input(
                    f"Select new subject {len(new_subjects) + 1} (enter the number or 0 to finish): ")
                if subject_choice == '0':
                    break
                elif subject_choice.isdigit() and 1 <= int(subject_choice) <= len(available_subjects):
                    subject_index = int(subject_choice) - 1
                    new_subjects.append(available_subjects[subject_index])
                else:
                    print("Invalid choice. Please try again.")

            while len(new_subjects) < 3:
                new_subjects.append(student_info[6:9][len(new_subjects)])

            students_data[update_index][6:9] = new_subjects

            with open("students.txt", "w") as file:
                for student_info in students_data:
                    file.write(','.join(student_info) + '\n')

            print(f"Subjects for {current_student_name} updated successfully.")
            break

            file.close()
        else:
            print("Invalid choice. Please try again.")

    file.close()
def accept_payment():
    def extract_numeric_amount(amount_str):
        numeric_part = amount_str.replace('RM', '').strip()
        return float(numeric_part)

    payer_name = input("Enter payer's name: ")
    receipt_number = input("Enter receipt number: ")
    payment_amount_str = input("Enter payment amount : ")
    payment_amount = extract_numeric_amount(payment_amount_str)
    payment_subject = input("Enter payment subject: ")
    payment_level = input("Enter payment level:")
    payment_method = input("Enter payment method (debit card/e-wallet/cash): ")


    receipt = f"{payer_name},{receipt_number},RM{payment_amount:.2f},{datetime.date.today()},{payment_subject},{payment_level},{payment_method}\n"

    with open("receipts.txt", "a") as file:
        file.write(receipt)

    print("Payment accepted and receipt recorded.")

    file.close()
def delete_student():
    try:
        student_name = input("Enter student name: ")
        level = input("Enter student level: ")
        month_of_enrollment = input("Month of enrollment:")
        contact = input("Enter contact number:")
        username = input("Please enter a username:")
        password = input("Please enter a password:")

        # Read all records from the file
        with open("students.txt", "r") as file:
            lines = file.readlines()

        # Create a flag to check if any record is deleted
        deleted = False

        # Write the records back to the file without the one to be deleted
        with open("students.txt", "w") as file:
            for line in lines:
                record = line.strip().split(',')
                if (record[0], record[1], record[2], record[3], record[4], record[5]) == (username, password, student_name, level, month_of_enrollment,contact):
                    print(f"{student_name} has been removed as a student.")
                    deleted = True
                else:
                    file.write(line)

        # Check if any record is deleted or not
        if not deleted:
            print("Student not found. No record deleted.")

        file.close()

    except ValueError:
        print("Invalid Value Entered.")
def accept_request():
    name = input("Please enter the student's name: ")

    with open("request.txt", "r") as file:
        lines = file.readlines()

    found = False
    updated_lines = []

    for line in lines:
        request_info = line.strip().split(",")
        student_name = request_info[0]

        if student_name == name:
            request = input("Please enter the status of the request (Successful or Fail): ")
            request_info[1] = request
            updated_line = ",".join(request_info) + "\n"
            updated_lines.append(updated_line)
            print("Done updating the request.")
            found = True
        else:
            updated_lines.append(line)

    if not found:
        print("No request found for the provided student's name.")
    else:
        print("Updated Request:")
        print("Student:", name)
        print("Request Status:", request)

    with open("request.txt", "w") as file:
        file.writelines(updated_lines)

    file.close()



def update_receptionist(username_to_update):
    #updating receptionist profile
    try:
        with open("receptionists.txt", "r") as file:
            lines = file.readlines()

        found = False
        updated_lines = []

        for line in lines:
            receptionist_info = line.strip().split(',')
            username = receptionist_info[0]

            if username == username_to_update:
                receptionist_phone = input("Enter new receptionist's phone number: ")

                receptionist_info[6] = receptionist_phone

                updated_line = ','.join(receptionist_info) + '\n'
                updated_lines.append(updated_line)

                found = True
                print( "The receptionist's information has been updated.")
            else:
                updated_lines.append(line)

        if not found:
            print("Receptionist not found with the provided username.")

        with open("receptionists.txt", "w") as file:
            file.writelines(updated_lines)

        file.close()

    except ValueError:
        print("Invalid Value Entered.")
def receptionist_menu():
    while True:
        print("1. Register student")
        print("2. Update subject enrollment of student")
        print("3. Accept payment")
        print("4. Delete student")
        print("5. Update profile")
        print("6. Accept request")
        print("0. Log out")
        choice = input("Enter your choice (1/2/3/4/5/6) or 0 to log out:")

        if choice == "1":
            register_student()
        elif choice == "2":
            update_subject_enrollment()
        elif choice == "3":
            accept_payment()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            username_to_update = input("Please enter username:")
            update_receptionist(username_to_update)
        elif choice == "6":
            accept_request()
        elif choice == "0":
            print("Logging out.")
            break
        else:
            print("Invalid choice. Please try again.")


#tutor function(Khor Renee, TP070235)
def add_class_information():
    #defining class information
    class_name = input("Enter the subject name for the class: ")
    class_schedule = input("Enter the class schedule: ")
    level = input("Please enter form:")
    if level == "1":
        charges = 150 * 3
    elif level == "2":
        charges = 150 * 3
    elif level == "3":
        charges = 150 * 3
    elif level == "4":
        charges = 200 * 3
    elif level == "5":
        charges = 200 * 3
    else:
        print(f"Invalid level input.")

    tutor_name = input("Enter your name (tutor's name): ")

    class_info = f"{class_name},{class_schedule},{level},RM{charges},{tutor_name}"

    with open("class.txt", "a") as file:
        file.write(class_info + '\n')
    file.close()
    print("Class information added successfully.")
def update_class_information():
    with open("class.txt", "r") as file:
        lines = file.readlines()

    if not lines:
        print("No class information available.")
        return

    display_all_classes()

    class_choice = input("Enter the number of the class to update (0 to cancel): ")
    if class_choice == '0':
        print("Update cancelled.")
        return

    try:
        class_choice = int(class_choice)
        if class_choice < 1 or class_choice > len(lines):
            print("Invalid choice. Please try again.")
            return
    except ValueError:
        print("Invalid choice. Please enter a valid number.")
        return

    class_info = lines[class_choice - 1].strip().split(',')

    if len(class_info) != 5:
        print("Error: Invalid class information format.")
        return

    class_name, class_schedule, level, charges, tutor_name = class_info

    print(f"Current Class Information for {class_name}:")
    print(f"Subject Name: {class_name}")
    print(f"Schedule: {class_schedule}")
    print(f"Tutor: {tutor_name}")

    updated_class_name = input("Enter updated subject name: ")
    updated_class_schedule = input("Enter updated schedule: ")
    updated_tutor_name = input("Enter updated tutor's name: ")

    updated_class_info = f"{updated_class_name},{updated_class_schedule},{level},{charges},{updated_tutor_name}\n"
    lines[class_choice - 1] = updated_class_info

    with open("class.txt", "w") as file:
        file.writelines(lines)

    print("Class information updated successfully.")

def display_all_classes():
    with open("class.txt", "r") as file:
        lines = file.readlines()

    if not lines:
        print("No class information available.")
        return

    print("Available Class Information:")
    for idx, line in enumerate(lines, start=1):
        class_info = line.strip().split(',')
        if len(class_info) == 5:
            class_name, class_schedule, level, charges, tutor_name = class_info
            print(
                f"{idx}. Subject Name: {class_name}, Schedule: {class_schedule}, Level: {level}, Charges: {charges}, Tutor: {tutor_name}")
        else:
            print(f"Error: Invalid class information format in line {idx}")

def delete_class_information():
    with open("class.txt", "r") as file:
        lines = file.readlines()

    if not lines:
        print("No class information available.")
        return

    display_all_classes()

    class_choice = input("Enter the number of the class to delete (0 to cancel): ")
    if class_choice == '0':
        print("Delete cancelled.")
        return

    try:
        class_choice = int(class_choice)
        if class_choice < 1 or class_choice > len(lines):
            print("Invalid choice. Please try again.")
            return
    except ValueError:
        print("Invalid choice. Please enter a valid number.")
        return

    deleted_class = lines.pop(class_choice - 1)

    with open("class.txt", "w") as file:
        file.writelines(lines)

    print(f"Deleted Class Information: {deleted_class.strip()}")
    print("Class information deleted successfully.")

def view_students_enrolled():
    level_options = ["Form 1", "Form 2", "Form 3", "Form 4", "Form 5"]
    subject_options = ["Chinese", "Bahasa Melayu", "English", "Mathematics", "Science"]

    level = input("Enter tutor's level (Form 1/Form 2/Form 3/Form 4/Form 5): ")
    while level not in level_options:
        print("Invalid input. Please choose from 'Form 1', 'Form 2', 'Form 3', 'Form 4', or 'Form 5'.")
        level = input("Enter tutor's level (Form 1/Form 2/Form 3/Form 4/Form 5): ")

    subject = input("Enter tutor's subject (Chinese/Bahasa Melayu/English/Mathematics/Science): ")
    while subject not in subject_options:
        print("Invalid input. Please choose from 'Chinese', 'Bahasa Melayu', 'English', 'Mathematics', 'Science.'")
        subject = input("Enter tutor's subject (Chinese/Bahasa Melayu/English/Mathematics/Science): ")

    with open("students.txt", "r") as file:
        students_data = file.readlines()

    matching_students = []
    for student_data in students_data:
        student_info = student_data.strip().split(',')
        _, _, name, student_level, _, _, *subjects, _ = student_info

        if subject in subjects and student_level == level:
            matching_students.append(name)

    if not matching_students:
        print(f"No students enrolled in {subject} at {level}.")
        return

    print(f"List of students enrolled in {subject} at {level}:")
    for idx, student_name in enumerate(matching_students, start=1):
        print(f"{idx}. {student_name}")
    file.close()

def update_tutor(username_to_update):
    #updating the tutor profile
    try:
        with open("tutors.txt", "r") as file:
            lines = file.readlines()

        found = False
        updated_lines = []

        for line in lines:
            tutor_info = line.strip().split(',')
            username = tutor_info[0]

            if username == username_to_update:
                tutor_name = input("Enter new tutor's name: ")
                tutor_level_options = str(input("Please enter new teaching level:")).lower()
                major_subject = str(input("Please enter tutor major teaching subject:"))

                tutor_info[2] = tutor_name
                tutor_info[4] = major_subject
                tutor_info[5] = tutor_level_options

                updated_line = ','.join(tutor_info) + '\n'
                updated_lines.append(updated_line)

                found = True
                print(f"{tutor_name}'s information has been updated.")
            else:
                updated_lines.append(line)

        if not found:
            print("Tutor not found with the provided username.")

        with open("tutors.txt", "w") as file:
            file.writelines(updated_lines)

        file.close()

    except ValueError:
        print("Invalid Value Entered.")

def tutor_menu():
    while True:
        print("1. Add class information")
        print("2. Update class information")
        print("3. Delete class information")
        print("4. View the list of student")
        print("5. Update profile")
        print("0. Log out")
        choice = input("Enter your choice (1/2/3/4/5) or 0 to log out: ")

        if choice == '1':
            add_class_information()
        elif choice == '2':
            update_class_information()
        elif choice == "3":
            delete_class_information()
        elif choice == "4":
            view_students_enrolled()
        elif choice == "5":
            username_to_update = input("Please enter username:")
            update_tutor(username_to_update)
        elif choice == "0":
            print("Logging out.")
            break
        else:
            print("Invalid choice. Please try again.")


# Student function (Lexi Voo Yung Jun, TP070874)
def view_schedule():
    student_name = input("Enter your name: ")

    with open("students.txt", "r") as file:
        for line in file:
            # Split the line into values, and extract name and subjects, '_' as a placeholder for unneeded values.
            student_info = line.strip().split(',')
            _, _, name, _, _,_, *subjects = student_info

            if name == student_name:
                #creating dictionaries for the subject schedule
                subject_schedule = {
                    "Chinese": "Monday",
                    "Bahasa Melayu": "Tuesday",
                    "English": "Wednesday",
                    "Mathematics": "Thursday",
                    "Science": "Friday"
                }

                chosen_subjects = [subject for subject in subjects if subject in subject_schedule]
                if chosen_subjects:
                    print("=" * 40)
                    print(f"Hello {name}, here is your class schedule:")
                    for subject in chosen_subjects:
                        print(f"{subject_schedule[subject]} = {subject}")
                        print("=" * 40)
                else:
                    print("No valid subjects found for the student.")
                break
        else:
            print("Student data not found. Please check your name.")
    file.close()
def send_request():
    student_name = input("Enter your name: ")
    request_description = input("Write your request description: ")

    with open("request.txt", "a") as file:
        file.write(f"{student_name},{request_description}\n")

    print("Request sent successfully.")
    file.close()
    # send the change request to the receptionist


def delete_request():
    student_name = input("Enter your name: ")
    #delete requests that was sent from "send_request" function

    with open("request.txt", "r") as file:
        requests = file.readlines()

    matching_requests = [request.strip().split(',') for request in requests if request.startswith(student_name + ',')]

    if not matching_requests:
        print("No requests found for your name.")
        return

    print(f"Requests sent by {student_name}:")
    #show all the request sent by student
    for idx, (name, description) in enumerate(matching_requests, start=1):
        print(f"{idx}. Request: {description}")

    #choose the choice by using enumrate
    request_choice = input("Enter the number of the request to delete (0 to cancel): ")

    try: # validation for succesfull or fail
        request_choice = int(request_choice)
        if request_choice == 0:
            print("Delete cancelled.")
            return
        if request_choice < 1:
            print("Invalid choice. Please try again.")
            return
    except ValueError:
        print("Invalid choice. Please enter a valid number.")
        return

    file.close()
    deleted_request = matching_requests.pop(request_choice - 1)

    with open("request.txt", "w") as file:
        for request in requests:
            if request.strip().split(',') != deleted_request:
                file.write(request)

    print(f"Deleted Request: {deleted_request[1]}")
    print("Request deleted successfully.")
    file.close()

def view_payment_status():
    def extract_numeric_amount(amount_str): #converting in RM, or remove any spaces if entered
        numeric_part = amount_str.replace('RM', '').strip()
        return float(numeric_part)
    student_name = input("Enter student's name: ")

    with open("receipts.txt", "r") as file:
        receipts = file.readlines()

    matching_receipts = [receipt.strip().split(',') for receipt in receipts if student_name in receipt]

    if not matching_receipts:
        print(f"No payment records found for {student_name}.")
        return

    #printing the receipt
    print(f"Payment records for {student_name}:")
    for idx, receipt_info in enumerate(matching_receipts, start=1):
        payer_name, receipt_number, payment_amount_str, date, payment_subject, payment_level, payment_method = receipt_info
        payment_amount = extract_numeric_amount(payment_amount_str)
        receipt_text = f"""
        Payer Name: {payer_name}
        Receipt Number: {receipt_number}
        Date: {date}
        Payment Amount: RM{payment_amount:.2f}
        Payment Subject: {payment_subject}
        Payment Level: {payment_level}
        Payment Method: {payment_method}
        Thank you for your payment!
        """
        print(receipt_text)

    file.close()

def update_student(username_to_update):
    #updating student profile (update subject and contact number)
    try:
        with open("students.txt", "r") as file:
            lines = file.readlines()

        found = False
        updated_lines = []

        for line in lines:
            student_info = line.strip().split(',')
            username = student_info[0]

            if username == username_to_update:
                student_name = input("Enter student name: ")
                subject_to_change = input("Enter subject to change (subject1/subject2/subject3): ")
                if subject_to_change not in ['subject1', 'subject2', 'subject3']:
                    print("Invalid subject. Please try again.")
                    return
                #enter new subject to be updated
                new_subject = input("Enter the new subject: ")
                new_contact = input("Enter new contact:")

                if subject_to_change == 'subject1':
                    student_info[6] = new_subject
                elif subject_to_change == 'subject2':
                    student_info[7] = new_subject
                elif subject_to_change == 'subject3':
                    student_info[8] = new_subject

                student_info[2] = student_name
                student_info[5] = new_contact

                updated_line = ','.join(student_info) + '\n'
                updated_lines.append(updated_line)

                found = True
                print(f"{student_name}'s information has been updated.")
            else:
                updated_lines.append(line)

        if not found:
            print("Student not found with the provided username.")

        with open("students.txt", "w") as file:
            file.writelines(updated_lines)

        file.close()

    except ValueError:
        print("Invalid Value Entered.")

def student_menu():
    while (True):
        print("1) view schedule")
        print("2) send request to change subject")
        print("3) check/delete request")
        print("4) view payment status")
        print("5) update profile")
        print("0) log out")
        choice = input("Enter your choice (1/2/3/4/5) or '0' to exit: ")
        if choice == '1':
            view_schedule()
        elif choice == '2':
            send_request()
        elif choice == '3':
            delete_request()
        elif choice == '4':
            view_payment_status()
        elif choice == '5':
            username_to_update = input("Please enter username:")
            update_student(username_to_update)
        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")




#Main program - discuss and done by all 4 members(Khu Zheng Nian, Khor Renee, Kok Jia Yin, Lexi Voo Yung Jun)
def read_login_data(role):
    #each login role with specific function, and open each text file
    login_data = {}
    if role == "Admin":
        filename = "admins.txt"
    elif role == "Receptionist":
        filename = "receptionists.txt"
    elif role == "Tutor":
        filename = "tutors.txt"
    elif role == "Student":
        filename = "students.txt"
    else:
        raise ValueError("Invalid role!")

    with open(filename, "r") as file:
        for line in file:
            records = line.strip().split(',')
            username = records[0]
            password = records[1]
            login_data[username] = password
    return login_data
    file.close()

# please select role inside main program
def display_menu():
    print("Welcome to Brilliant Tuition Centre (BTC) Management System")
    print("1. Admin")
    print("2. Receptionist")
    print("3. Tutor")
    print("4. Student")
    print("0. Exit")


def login(role):
    #read login data
    login_data = read_login_data(role)

    max_attempts = 3
    attempts = 0
    #check the maximum login times (3 times)

    while attempts < max_attempts:
        username = input("Enter your username: ")
        password = input("Enter your password: ")

        if username in login_data and login_data[username] == password:
            print(f"Logged in as {role} - Welcome, {username}!\n")
            return True, username
        else:
            attempts += 1
            remaining_attempts = max_attempts - attempts
            print(f"Invalid username or password. {remaining_attempts} attempts remaining.")

    if attempts == max_attempts:
        print("Maximum login attempts reached. Exiting BTC Management System.")
        exit()
def main():
    while True: # to prompt users to choose role and given respective functions
        display_menu()
        choice = input("Enter your choice (1/2/3/4) or 0 to exit: ")

        if choice == '1':
            login("Admin")
            admin_menu()
        elif choice == '2':
            login("Receptionist")
            receptionist_menu()
        elif choice == '3':
            login("Tutor")
            tutor_menu()
        elif choice == '4':
            login("Student")
            student_menu()
        elif choice == '0':
            print("Exiting BTC Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()


