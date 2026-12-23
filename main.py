import random


def load_questions(path):
    questions = []

    with open( path, "r",encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or "|" not in line:
                continue

            question , answer = line.split("|", 1)

            questions.append({
                "question": question.strip(),
                "answer": answer.strip()

            })
    return questions



def ask_question(q):
    print(q["question"])

    user_answer = input("Your answer: ").strip().lower()
    
    correct_answers = [
        answer.strip().lower()
        for answer in q["answer"].split(",")
    ]
    

    if user_answer in correct_answers:
        return True
    else:
        return False

def choose_language():
  print("\n-------- Programming Quiz --------")
  print("**Which language do you want to take a quiz on?**")
  print("1. Python")
  print("2. JAVA")
  print("3. C++")
  print("4. C")
  print("5. C#")
  print("6. HTML")
  print("7. CSS")


  choice = input("Choose a Language:")

  choice = choice.strip().lower()

  language = {
    "1": "python_questions.txt",
    "2": "java_questions.txt",
    "3": "c++_questions.txt",
    "4": "c_questions.txt",
    "5": "C#_questions.txt",
    "6": "html_questions.txt",
    "7": "css_questions.txt",

    "python": "python_questions.txt",
    "java": "java_questions.txt",
    "c++": "c++_questions.txt",
    "c": "c_questions.txt",
    "c#": "C#_questions.txt",
    "html": "html_questions.txt",
    "css": "css_questions.txt"
}

  return language.get(choice)



while True:

    file_name=choose_language()

    if file_name is None:
       print("Invalid choice! Please try again.")
       continue
    questions = load_questions("questions/"+file_name)

    if not questions:
        print("No question found!")
        break


    random.shuffle(questions)

    total = len(questions)
    print("\nTotal qurstions:", total)
    number = int(input("How many questions do you want to answer? "))
    number = max(0,min(number, total))

    score = 0
    wrong_answer=[]

    for q in questions[:number]:
        result= ask_question(q)

        if result:
          score += 1
          print("Correct!")

        else:
         wrong_answer.append(q)
         print("Incorrect!")

    percentage = (score / number) * 100 if number > 0 else 0

    print("\n==== QUIZ RESULTS ====")
    print("Total questions:", number)
    print("Correct answers:", score)
    print("Wrong answers:", len(wrong_answer))
    print(f"Percentage:{percentage:.2f}%")

    print("\n==== Wrong Answer ====")

    if wrong_answer:
     for q in wrong_answer:
        print("Question:", q["question"])
        print("Correct answer:", q["answer"])
        print("------------")

    else:
        print("Excellent! All answwers are correct!")

    play_agine= input("\nPlay agine? (y/n):").strip().lower()

    if play_agine !="y":
        print("Thanks for Answering the Questions")
        break