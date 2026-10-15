class Quest:
    def __init__ (self, question, option, answer):
        self.question=question
        self.option=option
        self.answer=answer

    def __repr__ (self):
        return f"{self.question}\n{self.option}\nAnswer: {self.answer}"