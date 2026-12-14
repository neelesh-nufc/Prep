# Interview Prep

Work through the folders in order. Folder names start with the priority.

Each folder has:
- `Topics.md`: the list of topics to complete, each with a study prompt to paste into an AI assistant
- `Tracker.xlsx`: set each topic to Yet to Start (red), In Progress (yellow) or Ready (green). When every topic is Ready, it shows **I am ready for the interview**.

| Folder | Area | Priority | Topics |
|---|---|---|---|
| `1_High_Coding_DSA_SQL` | Coding, DSA & SQL | HIGH | 37 |
| `2_High_LLM_RAG_Agents` | LLMs, RAG & Agents | HIGH | 44 |
| `3_High_ML_System_Design` | ML System Design | HIGH | 26 |
| `4_High_General_System_Design` | General System Design (HLD & LLD) | HIGH for product companies, MEDIUM otherwise | 39 |
| `5_Medium_ML_Fundamentals` | ML Fundamentals | MEDIUM-HIGH | 38 |
| `6_Medium_Statistics_Experimentation` | Statistics & Experimentation | MEDIUM (HIGH for Data Scientist roles) | 18 |
| `7_Medium_Projects_Behavioral` | Project Deep-Dives & Behavioral | MEDIUM (easy to win) | 23 |

## Prep Hub app

```bash
pip install streamlit openpyxl
streamlit run app.py
```

- **Dashboard**: progress per folder and how many topics are due for revision.
- **Browse**: pick a folder and topic, set its status, upload cheatsheet images (or attach images already in the folder), write quick notes and your STAR experience story, and copy the study prompt.
- **Daily Revision**: flashcards for topics that are due. Recall the topic first, reveal it, then mark it *Nailed it* (the gap before the next review grows: 1, 2, 4, 7, 14, 30, 60 days) or *Shaky* (it comes back tomorrow).

Images are saved in `<folder>/cheatsheets/<topic #>/`. Notes, stories and revision history are saved in `prep_data.json`. Use **Sync statuses → Tracker.xlsx** in the sidebar to copy statuses back into a folder's tracker.
