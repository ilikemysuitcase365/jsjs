import requests
url = "https://opentdb.com/api.php? amount=5&type=multiple"
response = requests.get(url)
if response.status_code == 200:
    trivia_data = response.json()
    score = 0
    for i, question_data in enumerate(trivia_data['results']):
        print(f"Question {i+1}: {question_data['question']}")
        options = question_data['incorrect_answers'] + [question_data['correct_answer']]
        for j, option in enumerate(options):
            print(f"{j+1}. {option}")
        answer = input("Enter the number of your answer: ")
        if options[int(answer)-1] == question_data['correct_answer']:
            score += 1
            print("Correct!")
        else:
            print(f"Wrong! The correct answer was {question_data['correct_answer']}")
        print("\n")
    print(f"Your final score is {score}/{len(trivia_data['results'])}")
else:
    print("Failed to retrieve trivia data")