class User:
    next_id = 1
    def __init__(self, next_id):
        self.id = User.next_id
        User.next_id += next_id

class Planet:
    GRAVITY_EARTH = 9.8
    GRAVITY_MARS = 3.7

    @staticmethod
    def weight_on_earth(mass):
        return mass * Planet.GRAVITY_EARTH

    @staticmethod
    def weight_on_mars(mass):
        return mass * Planet.GRAVITY_MARS

class Quiz:
    total_quizzes = 0
    average_score = 0

    def __init__(self, student_name, score):
        self.student_name = student_name
        self.score = score

        Quiz.average_score = ((Quiz.average_score * Quiz.total_quizzes + score) / (Quiz.total_quizzes + 1))
        Quiz.total_quizzes += 1

class BankAccount:
    interest_rate = 0

    @staticmethod
    def set_interest_rate(new_rate):
        BankAccount.interest_rate = new_rate

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def apply_interest(self):
        self.balance += self.balance * BankAccount.interest_rate
        return self.balance