class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def avg_grade(self):
        all_grades = []
        for grades in self.grades.values():
            all_grades += grades
        if not all_grades:
            return 0
        return round(sum(all_grades) / len(all_grades), 1)

    def __str__(self):
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за домашние задания: {self.avg_grade()}\n'
            f'Курсы в процессе изучения: {", ".join(self.courses_in_progress)}\n'
            f'Завершенные курсы: {", ".join(self.finished_courses)}'
        )

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.avg_grade() < other.avg_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.avg_grade() == other.avg_grade()
        return NotImplemented


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def avg_grade(self):
        all_grades = []
        for grades in self.grades.values():
            all_grades += grades
        if not all_grades:
            return 0
        return round(sum(all_grades) / len(all_grades), 1)

    def __str__(self):
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за лекции: {self.avg_grade()}'
        )

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_grade() < other.avg_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_grade() == other.avg_grade()
        return NotImplemented


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}'
        )


def average_hw_grade(students, course):
    grades = []
    for student in students:
        if course in student.grades:
            grades += student.grades[course]
    if not grades:
        return 0
    return round(sum(grades) / len(grades), 1)


def average_lecture_grade(lecturers, course):
    grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            grades += lecturer.grades[course]
    if not grades:
        return 0
    return round(sum(grades) / len(grades), 1)

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Пётр', 'Петров')

reviewer1 = Reviewer('Сергей', 'Сергеев')
reviewer2 = Reviewer('Анна', 'Аннова')

student1 = Student('Ruoy', 'Eman', 'your_gender')
student2 = Student('Alex', 'Fox', 'your_gender')

student1.courses_in_progress += ['Python', 'Git']
student2.courses_in_progress += ['Python', 'Git']

student1.finished_courses += ['Введение в программирование']
student2.finished_courses += ['Введение в программирование']

lecturer1.courses_attached += ['Python', 'Git']
lecturer2.courses_attached += ['Python', 'Git']

reviewer1.courses_attached += ['Python', 'Git']
reviewer2.courses_attached += ['Python', 'Git']

reviewer1.rate_hw(student1, 'Python', 10)
reviewer2.rate_hw(student1, 'Git', 9)
reviewer1.rate_hw(student2, 'Python', 8)
reviewer2.rate_hw(student2, 'Git', 7)

student1.rate_lecture(lecturer1, 'Python', 10)
student2.rate_lecture(lecturer1, 'Git', 9)
student1.rate_lecture(lecturer2, 'Python', 8)
student2.rate_lecture(lecturer2, 'Git', 7)

print(student1)
print(student2)
print(lecturer1)
print(lecturer2)
print(reviewer1)
print(reviewer2)

print(student1 > student2)
print(lecturer1 == lecturer2)

print(average_hw_grade([student1, student2], 'Python'))
print(average_lecture_grade([lecturer1, lecturer2], 'Python'))