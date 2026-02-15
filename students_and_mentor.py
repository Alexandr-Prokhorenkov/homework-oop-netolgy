class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (
            isinstance(lecturer, Lecturer)
            and course in self.courses_in_progress
            and course in lecturer.courses_attached
            and 1 <= grade <= 10
        ):
            lecturer.grades.setdefault(course, []).append(grade)
        else:
            return 'Ошибка'

    def _avg_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        if not all_grades:
            return 0.0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self._avg_grade()
        in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else '—'
        finished = ', '.join(self.finished_courses) if self.finished_courses else '—'

        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {avg:.1f}\n"
            f"Курсы в процессе изучения: {in_progress}\n"
            f"Завершенные курсы: {finished}"
        )

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._avg_grade() < other._avg_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._avg_grade() <= other._avg_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._avg_grade() == other._avg_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._avg_grade() > other._avg_grade()

    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._avg_grade() >= other._avg_grade()
    

        
class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _avg_grade(self):
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        if not all_grades:
            return 0.0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self._avg_grade()
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за лекции: {avg:.1f}"
        )

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._avg_grade() < other._avg_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._avg_grade() <= other._avg_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._avg_grade() == other._avg_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._avg_grade() > other._avg_grade()

    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._avg_grade() >= other._avg_grade()

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
            and 1 <= grade <= 10
        ):
            student.grades.setdefault(course, []).append(grade)
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


def average_hw_grade_for_course(students, course):
    """Средняя оценка за ДЗ по всем студентам для конкретного курса."""
    grades = []
    for student in students:
        if course in student.grades:
            grades.extend(student.grades[course])

    if not grades:
        return 0.0
    return sum(grades) / len(grades)


def average_lecture_grade_for_course(lecturers, course):
    """Средняя оценка за лекции по всем лекторам для конкретного курса."""
    grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            grades.extend(lecturer.grades[course])

    if not grades:
        return 0.0
    return sum(grades) / len(grades)


# 2 студента
student1 = Student('Александра', 'Смирнова', 'Ж')
student2 = Student('Иван', 'Иванов', 'М')

student1.courses_in_progress += ['JavaScript', 'Git']
student1.finished_courses += ['Фронтенд разработка']

student2.courses_in_progress += ['Python']
student2.finished_courses += ['Введение в программирование']

# 2 лектора
lecturer1 = Lecturer('Андрей', 'Иванов')
lecturer2 = Lecturer('Пётр', 'Петров')

lecturer1.courses_attached += ['JavaScript', 'Git']
lecturer2.courses_attached += ['Python']

# 2 проверяющих
reviewer1 = Reviewer('Пётр', 'Кузнецов')
reviewer2 = Reviewer('Анна', 'Орлова')

reviewer1.courses_attached += ['JavaScript', 'Git']
reviewer2.courses_attached += ['Python']

# --- проверяющие ставят оценки студентам (rate_hw)

reviewer1.rate_hw(student1, 'JavaScript', 10)
reviewer1.rate_hw(student1, 'JavaScript', 9)
reviewer1.rate_hw(student1, 'Git', 8)

reviewer2.rate_hw(student2, 'Python', 9)
reviewer2.rate_hw(student2, 'Python', 7)

# --- студенты ставят оценки лекторам (rate_lecture)

student1.rate_lecture(lecturer1, 'JavaScript', 9)
student1.rate_lecture(lecturer1, 'Git', 10)

student2.rate_lecture(lecturer2, 'Python', 8)
student2.rate_lecture(lecturer2, 'Python', 9)

print(reviewer1)
print()
print(reviewer2)
print()
print(student1)
print()
print(student2)
print()
print(lecturer1)
print()
print(lecturer2)

# --- сравнения
print()
print("student1 > student2:", student1 > student2)
print("lecturer1 > lecturer2:", lecturer1 > lecturer2)

# --- средние по курсу
students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

print()
print("Средняя оценка за ДЗ по JavaScript (все студенты):",
      round(average_hw_grade_for_course(students_list, 'JavaScript'), 2))

print("Средняя оценка за ДЗ по Python (все студенты):",
      round(average_hw_grade_for_course(students_list, 'Python'), 2))

print("Средняя оценка за лекции по JavaScript (все лекторы):",
      round(average_lecture_grade_for_course(lecturers_list, 'JavaScript'), 2))

print("Средняя оценка за лекции по Python (все лекторы):",
      round(average_lecture_grade_for_course(lecturers_list, 'Python'), 2))