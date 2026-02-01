# Interview Simulation Engine

## Overview
This project implements a **rule-based, stateful, and adaptive Interview Simulation Engine** inspired by real-world AI-driven interview platforms used in EdTech and HRTech.  
The engine processes structured interview logs, applies scoring, timing, and termination rules, and produces a **final Interview Readiness Score**.

---

## Features

- **Stateful Simulation:** Keeps track of total score, time spent, and consecutive wrong answers.
- **Adaptive Behavior:** Applies early termination if performance is poor or time limit exceeded.
- **Configurable Rules:** Easy to adjust scoring, max time, max wrong answers, and slow response penalties.
- **Robust Validation:** Checks for invalid inputs and handles edge cases.
- **JSON Input Support:** Reads structured interview logs from `input.json`.
- **Clear Output:** Prints final score, readiness level, and termination reason.

---

## Input Format (`input.json`)

```json
{
  "candidate_id": "CAND_101",
  "interview_log": [
    { "question_id": 1, "correct": true,  "response_time": 32 },
    { "question_id": 2, "correct": true,  "response_time": 68 },
    { "question_id": 3, "correct": false, "response_time": 45 },
    { "question_id": 4, "correct": false, "response_time": 38 },
    { "question_id": 5, "correct": false, "response_time": 42 }
  ]
}
