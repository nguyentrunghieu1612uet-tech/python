class Student:
    def __init__ (self,name:str,scores:list[float]):
        self.name=name
        self.score=scores
    def average(self) -> float:
        if not self.scores:
            return 0.0
        return sum(self.scores)/len(self.scores)
    def add_score(self,score):
        self.scores.append(score)
