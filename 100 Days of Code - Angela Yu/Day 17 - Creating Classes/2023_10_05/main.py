from data import question_data
from question_model import Question
from quiz_brain import QuizBrain

question_bank = []

# Create a list of objects of class Question that use the question_data as the model
for i in question_data:
    question = Question(i['text'], i['answer'])
    question_bank.append(question)

quiz_brain = QuizBrain(question_bank)

while quiz_brain.still_has_questions():
    quiz_brain.next_question()