studentdata={
"id1":{"name": "Sara", "class": "V","subject_integration": "english,maths,science"},
"id2":{"name": "David", "class": "V","subject_integration":"english,maths,science"},
"id3":{"name": "Sara", "class": "V","subject_integration": "english,maths,science"},
"id4":{"name": "Surya", "class": "V","subject_integration": "english,maths,science"},
}
result={}
seen_key=[]
for student_id, details in studentdata.items():
    uniqe_key=(details["name"],details["class"],details["subject_integration"])

    if uniqe_key is not seen_key:
        seen_key.append(uniqe_key)
        result[student_id]=details
for k,v in result.items():
    print(k,":",v)