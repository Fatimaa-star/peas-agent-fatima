

def study_agent(time, exam_near):
    if exam_near and time < 2:
        return "Revise important topics"
    elif exam_near:
        return "Practice past papers"
    else:
        return "Learn new concepts"


print(study_agent(1, True))