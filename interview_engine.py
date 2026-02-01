"""
Interview Simulation Engine
Reads input.json and produces Interview Readiness Score
"""

import json
from typing import Dict, List


class InterviewEngine:
    def __init__(self, config: Dict):
        # Configurable rules
        self.MAX_TIME = config.get("MAX_TIME", 600)
        self.MAX_WRONG = config.get("MAX_WRONG", 3)
        self.SCORE_CORRECT = config.get("SCORE_CORRECT", 10)
        self.SCORE_WRONG = config.get("SCORE_WRONG", -5)
        self.SLOW_RESPONSE_LIMIT = config.get("SLOW_RESPONSE_LIMIT", 60)
        self.TIME_PENALTY = config.get("TIME_PENALTY", -2)

        # State
        self.total_score = 0
        self.time_spent = 0
        self.consecutive_wrong = 0
        self.interview_active = True
        self.termination_reason = None

    # ---------- Validation ----------
    def validate_entry(self, entry: Dict):
        required = {"question_id", "correct", "response_time"}

        if not required.issubset(entry.keys()):
            raise ValueError(f"Invalid entry format: {entry}")

        if not isinstance(entry["correct"], bool):
            raise ValueError("Field 'correct' must be boolean")

        if entry["response_time"] < 0:
            raise ValueError("Response time cannot be negative")

    # ---------- Core Logic ----------
    def process_entry(self, entry: Dict):
        if not self.interview_active:
            return

        self.validate_entry(entry)

        self.time_spent += entry["response_time"]

        if entry["correct"]:
            self.total_score += self.SCORE_CORRECT
            self.consecutive_wrong = 0
        else:
            self.total_score += self.SCORE_WRONG
            self.consecutive_wrong += 1

        if entry["response_time"] > self.SLOW_RESPONSE_LIMIT:
            self.total_score += self.TIME_PENALTY

        if self.consecutive_wrong >= self.MAX_WRONG:
            self.interview_active = False
            self.termination_reason = "Too many consecutive wrong answers"

        if self.time_spent > self.MAX_TIME:
            self.interview_active = False
            self.termination_reason = "Time limit exceeded"

    # ---------- Run ----------
    def run(self, interview_log: List[Dict]):
        if not interview_log:
            self.interview_active = False
            self.termination_reason = "Empty interview log"
            return self.final_result()

        for entry in interview_log:
            if not self.interview_active:
                break
            self.process_entry(entry)

        return self.final_result()

    # ---------- Final Result ----------
    def final_result(self):
        final_score = max(0, min(100, self.total_score))

        if final_score >= 70:
            readiness = "Interview Ready"
        elif final_score >= 40:
            readiness = "Needs Improvement"
        else:
            readiness = "Not Ready"

        return {
            "final_score": final_score,
            "readiness_level": readiness,
            "terminated_early": not self.interview_active,
            "termination_reason": self.termination_reason
        }


# ---------------- MAIN ----------------
if __name__ == "__main__":

    # Load JSON input
    with open("input.json", "r") as file:
        data = json.load(file)

    candidate_id = data.get("candidate_id")
    interview_log = data.get("interview_log", [])

    CONFIG = {
        "MAX_TIME": 600,
        "MAX_WRONG": 3,
        "SCORE_CORRECT": 10,
        "SCORE_WRONG": -5,
        "SLOW_RESPONSE_LIMIT": 60,
        "TIME_PENALTY": -2
    }

    engine = InterviewEngine(CONFIG)
    result = engine.run(interview_log)

    print("\n========= INTERVIEW RESULT =========")
    print(f"Candidate ID       : {candidate_id}")
    print(f"Final Score        : {result['final_score']}")
    print(f"Readiness Level    : {result['readiness_level']}")
    print(f"Terminated Early   : {result['terminated_early']}")
    print(f"Termination Reason : {result['termination_reason']}")
    print("===================================\n")
