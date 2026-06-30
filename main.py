Gradebook = {"name": "Haraksh", "Grade": 82}
Gradebook1 ={"name": "Steven", "Grade": 102}
gradebook2 ={"name": "Sherwin", "Grade": 95}
gradebook3 ={"name": "Bertal", "Grade": 99}
gradebook4 ={"name": "Methma", "Grade": 62}
for i in range(1):
  sum = Gradebook.get("Grade")+Gradebook1.get("Grade")+gradebook2.get("Grade")+gradebook3.get("Grade")+gradebook4.get("Grade")
  class_average = sum/5
print(f"Class average: {class_average}")
print(f"The lowest score was {gradebook4.get("Grade")}")
print(f"The highest score was {Gradebook1.get("Grade")}")

#input1 = input("Student name: ")
#if input1 == Gradebook.get("name"):
#  print(Gradebook)
#elif input1 == Gradebook1.get("name"):
#  print(Gradebook1)
#elif input1 == gradebook2.get("name"):
#  print(gradebook2)
#elif input1 == gradebook3.get("name"):
#  print(gradebook3)
#elif input1 == gradebook4.get("name"):
#  print(gradebook4)
#else:
#  print("Sorry. Not found.")
