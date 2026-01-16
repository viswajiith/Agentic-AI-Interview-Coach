import random
from agent.memory import Memory
from agent.evaluator import rule_score
from agent.feedback import basic_feedback
from agent.llm import ollama_feedback
from agent.planner import strategy

class InterviewAgent:
    def __init__(self, questions):
        self.questions = questions
        self.memory = Memory()

    def get_question(self, category):
        return random.choice(self.questions[category])

    def process_answer(self, category, question, answer):
        score = rule_score(answer)
        rule_fb = basic_feedback(score)
        llm_fb = ollama_feedback(question, answer)

        self.memory.store(category, question, score)
        mode = strategy(self.memory.average_score())

        return score, rule_fb, llm_fb, mode
