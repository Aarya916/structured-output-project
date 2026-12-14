from schema import StudentData

student = StudentData(
    name="Rahul",
    degree="Computer Engineering",
    skills=["Python", "Java", "SQL"],
    experience_years=2,
)

print(student.model_dump_json(indent=4))