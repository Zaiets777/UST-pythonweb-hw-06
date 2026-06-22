import random
from faker import Faker
from db import SessionLocal
from models import Group, Student, Teacher, Subject, Grade
from datetime import datetime, timedelta

# Використовуємо українську локалізацію для імен
fake = Faker('uk_UA')

def seed_db():
    db = SessionLocal()
    try:
        # 1. Створюємо 3 групи
        group_names = ['КН-21', 'ПЗ-22', 'ІН-23']
        groups = [Group(name=name) for name in group_names]
        db.add_all(groups)
        db.commit()

        # 2. Створюємо викладачів (3-5)
        teachers = [Teacher(fullname=fake.name()) for _ in range(random.randint(3, 5))]
        db.add_all(teachers)
        db.commit()

        # 3. Створюємо предмети (5-8)
        subject_names = ["Вища математика", "Програмування", "Історія України", 
                         "Філософія", "Англійська мова", "Бази даних", 
                         "Фізика", "Кібербезпека"]
        
        # Вибираємо випадкову кількість предметів від 5 до 8
        selected_subjects = random.sample(subject_names, random.randint(5, 8))
        subjects = [Subject(name=name, teacher_id=random.choice(teachers).id) for name in selected_subjects]
        db.add_all(subjects)
        db.commit()

        # 4. Створюємо студентів (30-50)
        students = [Student(fullname=fake.name(), group_id=random.choice(groups).id) for _ in range(random.randint(30, 50))]
        db.add_all(students)
        db.commit()

        # 5. Створюємо оцінки (до 20 у кожного студента з різних предметів)
        grades = []
        for student in students:
            # Кожному студенту генеруємо від 10 до 20 оцінок
            for _ in range(random.randint(10, 20)):
                # Випадкова дата за останній навчальний рік (приблизно 300 днів)
                random_date = datetime.now().date() - timedelta(days=random.randint(0, 300))
                grades.append(Grade(
                    student_id=student.id,
                    subject_id=random.choice(subjects).id,
                    grade=random.randint(1, 12),  # Оцінки за 12-бальною шкалою
                    date_received=random_date
                ))
        db.add_all(grades)
        db.commit()
        
        print("Базу даних успішно заповнено випадковими даними!")

    except Exception as e:
        print(f"Сталася помилка: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_db()