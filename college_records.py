# IT410 - Week 10: Classes Assignment
# Student: Christopher Chukwuemeka Simeon Okoro
# Description: Gathers validated instructor and student records using OOP inheritance
#              and displays all entries stored in the college_records list.


class Validator:
    """Provides validation methods for user inputs."""

    # Disallowed characters for names (includes digits and specified special characters)
    INVALID_NAME_CHARS = set('!"@#$%^&*()_=+,<>/?;:[]{}\\0123456789')

    # Disallowed characters for email addresses (as specified in assignment rules)
    INVALID_EMAIL_CHARS = set('!"\'#$%^&*()=+,<>/?;:[]{}\\')

    def validate_role(self, role):
        """Checks that the individual type is either 'instructor' or 'student'."""
        cleaned = role.strip().lower()
        return cleaned in ("instructor", "student")

    def validate_required_text(self, text):
        """Checks that a required string field is not empty or whitespace-only."""
        return len(text.strip()) > 0

    def validate_student_id(self, student_id):
        """Validates that Student ID is required, numeric, and 7 or fewer digits long."""
        cleaned = student_id.strip()
        return cleaned.isdigit() and 1 <= len(cleaned) <= 7

    def validate_instructor_id(self, instructor_id):
        """Validates that Instructor ID is required, numeric, and 5 or fewer digits long."""
        cleaned = instructor_id.strip()
        return cleaned.isdigit() and 1 <= len(cleaned) <= 5

    def validate_name(self, name):
        """
        Validates that name is required, contains no forbidden characters or digits,
        and is primarily comprised of upper- and lower-case letters.
        """
        cleaned = name.strip()
        if not cleaned:
            return False

        # Reject if any forbidden character or digit is present
        for char in cleaned:
            if char in self.INVALID_NAME_CHARS:
                return False

        # Ensure the majority of characters are alphabetic letters
        letter_count = sum(1 for char in cleaned if char.isalpha())
        return letter_count > 0 and letter_count >= (len(cleaned) / 2)

    def validate_email(self, email):
        """
        Validates that email is required, contains no forbidden characters,
        has a basic user@domain.ext structure, and is primarily alphanumeric.
        """
        cleaned = email.strip()
        if not cleaned or " " in cleaned:
            return False

        # Reject if any forbidden character is present
        for char in cleaned:
            if char in self.INVALID_EMAIL_CHARS:
                return False

        # Basic structural check for '@' and a '.' in the domain portion
        if "@" not in cleaned or cleaned.count("@") != 1:
            return False
        local_part, domain_part = cleaned.split("@")
        if not local_part or "." not in domain_part or domain_part.startswith(".") or domain_part.endswith("."):
            return False

        # Ensure the email is primarily comprised of alphanumeric characters
        alnum_count = sum(1 for char in cleaned if char.isalnum())
        return alnum_count >= (len(cleaned) / 2)


class Person:
    """Base parent class representing an individual at the college."""

    def __init__(self, name, email):
        self.name = name.strip()
        self.email = email.strip()

    def displayInformation(self):
        """Displays shared personal details."""
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")


class Student(Person):
    """Child class representing a student, inheriting from Person."""

    def __init__(self, name, email, student_id, program_of_study):
        # Call parent constructor to initialize name and email
        super().__init__(name, email)
        self.student_id = student_id.strip()
        self.program_of_study = program_of_study.strip()

    def displayInformation(self):
        """Displays all collected information for a Student."""
        print("-" * 45)
        print("Role: Student")
        super().displayInformation()
        print(f"Student ID: {self.student_id}")
        print(f"Program of Study: {self.program_of_study}")


class Instructor(Person):
    """Child class representing an instructor, inheriting from Person."""

    def __init__(self, name, email, instructor_id, last_institution, highest_degree):
        # Call parent constructor to initialize name and email
        super().__init__(name, email)
        self.instructor_id = instructor_id.strip()
        self.last_institution = last_institution.strip()
        self.highest_degree = highest_degree.strip()

    def displayInformation(self):
        """Displays all collected information for an Instructor."""
        print("-" * 45)
        print("Role: Instructor")
        super().displayInformation()
        print(f"Instructor ID: {self.instructor_id}")
        print(f"Last Institution Graduated From: {self.last_institution}")
        print(f"Highest Degree Earned: {self.highest_degree}")


def get_valid_input(prompt_message, validation_func, error_message):
    """Helper function that repeatedly prompts the user until input passes validation."""
    while True:
        user_value = input(prompt_message)
        if validation_func(user_value):
            return user_value.strip()
        print(f"Invalid input: {error_message}\n")


def main():
    """Main program loop to gather and display college records."""
    validator = Validator()
    college_records = []

    print("=== College Records Entry System ===")

    while True:
        # 1. Determine individual type (instructor or student)
        role = get_valid_input(
            "\nEnter individual type (instructor or student): ",
            validator.validate_role,
            "Please enter either 'instructor' or 'student'."
        ).lower()

        # 2. Gather common information (name and email)
        name = get_valid_input(
            "Enter full name: ",
            validator.validate_name,
            "Name is required, must use letters, and cannot contain numbers or special symbols."
        )

        email = get_valid_input(
            "Enter email address: ",
            validator.validate_email,
            "Email is required, must be mostly alphanumeric with '@', and cannot contain disallowed symbols."
        )

        # 3. Gather role-specific information and create the appropriate class instance
        if role == "student":
            student_id = get_valid_input(
                "Enter Student ID (7 or fewer digits): ",
                validator.validate_student_id,
                "Student ID is required and must be a number with 7 or fewer digits."
            )
            program = get_valid_input(
                "Enter Program of Study: ",
                validator.validate_required_text,
                "Program of study cannot be blank."
            )

            # Instantiate Student and append to college_records
            record = Student(name, email, student_id, program)
            college_records.append(record)

        else:
            instructor_id = get_valid_input(
                "Enter Instructor ID (5 or fewer digits): ",
                validator.validate_instructor_id,
                "Instructor ID is required and must be a number with 5 or fewer digits."
            )
            institution = get_valid_input(
                "Enter name of last institution graduated from: ",
                validator.validate_required_text,
                "Last institution cannot be blank."
            )
            degree = get_valid_input(
                "Enter highest degree earned: ",
                validator.validate_required_text,
                "Highest degree earned cannot be blank."
            )

            # Instantiate Instructor and append to college_records
            record = Instructor(name, email, instructor_id, institution, degree)
            college_records.append(record)

        print("Record saved successfully!")

        # 4. Ask user if they want to add another individual
        while True:
            cont = input("\nWould you like to add another individual? (yes/no): ").strip().lower()
            if cont in ("yes", "y", "no", "n"):
                break
            print("Please enter 'yes' or 'no'.")

        if cont in ("no", "n"):
            break

    # 5. Print out all entries in the college_records list using displayInformation()
    print("\n" + "=" * 45)
    print(f"ALL COLLECTED COLLEGE RECORDS ({len(college_records)} Total)")
    print("=" * 45)

    for person in college_records:
        person.displayInformation()

    print("-" * 45)
    print("End of records.")


if __name__ == "__main__":
    main()
