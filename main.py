grades = {'alice':95,'michael':87,'john':53,'samuel':99}
total = 0
for score in grades.values():
    total = total+score
average = total/len(grades)
print('class average', average)
top_student = max(grades,key = grades.get)
bottom_student = min(grades,key = grades.get)
print('top scorer is', top_student, 'with', grades[top_student])
print('bottom scorer is', bottom_student, 'with', grades[bottom_student])
name = input('enter student name to look up')
score = grades.get(name)
if score is not None:
    print(name, 'score is', score)
else:
    print('sorry name not found')
    
