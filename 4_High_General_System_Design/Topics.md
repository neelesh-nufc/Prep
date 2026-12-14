# General System Design (HLD & LLD)

**Priority:** HIGH for product companies, MEDIUM otherwise

**Why it matters:** Product companies often run a general system design round even for ML and AI roles, and ML serving questions build on these same building blocks.

Track your progress in `Tracker.xlsx` in this folder. Topic numbers match the tracker.

Each topic has a study prompt. Copy it into an AI assistant (Claude, ChatGPT, etc.) to learn the topic and get quizzed until you're interview-ready.


## Design Framework

### 1. Functional and non-functional requirements

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Functional and non-functional requirements" (Design Framework, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Show how this step fits into a 45-minute system design interview, what a senior candidate says here, and the trade-offs interviewers probe. Then give me a scenario and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 2. Back-of-the-envelope estimation (QPS, storage, bandwidth)

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Back-of-the-envelope estimation (QPS, storage, bandwidth)" (Design Framework, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Show how this step fits into a 45-minute system design interview, what a senior candidate says here, and the trade-offs interviewers probe. Then give me a scenario and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 3. API design (REST, gRPC) and data modeling

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "API design (REST, gRPC) and data modeling" (Design Framework, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Show how this step fits into a 45-minute system design interview, what a senior candidate says here, and the trade-offs interviewers probe. Then give me a scenario and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 4. High-level diagram, deep dives and bottlenecks

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "High-level diagram, deep dives and bottlenecks" (Design Framework, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Show how this step fits into a 45-minute system design interview, what a senior candidate says here, and the trade-offs interviewers probe. Then give me a scenario and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 5. Discussing trade-offs clearly

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Discussing trade-offs clearly" (Design Framework, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Show how this step fits into a 45-minute system design interview, what a senior candidate says here, and the trade-offs interviewers probe. Then give me a scenario and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```


## Fundamentals

### 6. Latency vs throughput

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Latency vs throughput" (Fundamentals, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 7. Vertical vs horizontal scaling

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Vertical vs horizontal scaling" (Fundamentals, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 8. Availability, reliability and SLAs

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Availability, reliability and SLAs" (Fundamentals, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 9. CAP theorem and consistency models

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "CAP theorem and consistency models" (Fundamentals, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```


## Building Blocks

### 10. Load balancers

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Load balancers" (Building Blocks, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 11. Caching: CDN, Redis, eviction policies, cache invalidation

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Caching: CDN, Redis, eviction policies, cache invalidation" (Building Blocks, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 12. SQL vs NoSQL databases

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "SQL vs NoSQL databases" (Building Blocks, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 13. Database indexing

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Database indexing" (Building Blocks, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 14. Replication

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Replication" (Building Blocks, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 15. Sharding / partitioning and consistent hashing

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Sharding / partitioning and consistent hashing" (Building Blocks, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 16. Message queues and pub/sub (Kafka)

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Message queues and pub/sub (Kafka)" (Building Blocks, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 17. Object / blob storage

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Object / blob storage" (Building Blocks, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 18. API gateway and rate limiting

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "API gateway and rate limiting" (Building Blocks, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 19. Search systems (Elasticsearch basics)

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Search systems (Elasticsearch basics)" (Building Blocks, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```


## Distributed Systems

### 20. Idempotency, retries and backoff

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Idempotency, retries and backoff" (Distributed Systems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 21. Leader election and consensus basics

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Leader election and consensus basics" (Distributed Systems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 22. Distributed transactions and the saga pattern

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Distributed transactions and the saga pattern" (Distributed Systems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 23. Event-driven architecture

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Event-driven architecture" (Distributed Systems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 24. Microservices vs monolith

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Microservices vs monolith" (Distributed Systems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 25. Observability: logging, metrics, tracing

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Observability: logging, metrics, tracing" (Distributed Systems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain how it works, the key trade-offs, where it shows up in real large-scale systems (including ML and AI platforms), and how to discuss it in a system design interview, describing a simple diagram in words. Then give me a scenario question and let me answer before you critique it. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```


## Low-Level Design (LLD)

### 26. OOP principles and SOLID

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "OOP principles and SOLID" (Low-Level Design (LLD), part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain the concept with clear examples, then give me a low-level design problem to solve in Python (classes, interfaces, key methods). Let me write it first, then review my design and show a clean reference solution. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 27. Design patterns: factory, strategy, observer, singleton

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Design patterns: factory, strategy, observer, singleton" (Low-Level Design (LLD), part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain the concept with clear examples, then give me a low-level design problem to solve in Python (classes, interfaces, key methods). Let me write it first, then review my design and show a clean reference solution. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 28. LLD problem: LRU cache

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "LLD problem: LRU cache" (Low-Level Design (LLD), part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain the concept with clear examples, then give me a low-level design problem to solve in Python (classes, interfaces, key methods). Let me write it first, then review my design and show a clean reference solution. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 29. LLD problem: rate limiter

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "LLD problem: rate limiter" (Low-Level Design (LLD), part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain the concept with clear examples, then give me a low-level design problem to solve in Python (classes, interfaces, key methods). Let me write it first, then review my design and show a clean reference solution. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 30. LLD problem: parking lot

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "LLD problem: parking lot" (Low-Level Design (LLD), part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Explain the concept with clear examples, then give me a low-level design problem to solve in Python (classes, interfaces, key methods). Let me write it first, then review my design and show a clean reference solution. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```


## Classic Design Problems

### 31. URL shortener

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "URL shortener" (Classic Design Problems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Act as the interviewer and run a 45-minute mock system design interview for this problem. Ask clarifying questions back, let me drive the design (requirements, estimates, API, data model, high-level design, deep dives), push with follow-ups, then give me a model answer and a scored critique. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 32. Rate limiter (distributed)

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Rate limiter (distributed)" (Classic Design Problems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Act as the interviewer and run a 45-minute mock system design interview for this problem. Ask clarifying questions back, let me drive the design (requirements, estimates, API, data model, high-level design, deep dives), push with follow-ups, then give me a model answer and a scored critique. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 33. News feed

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "News feed" (Classic Design Problems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Act as the interviewer and run a 45-minute mock system design interview for this problem. Ask clarifying questions back, let me drive the design (requirements, estimates, API, data model, high-level design, deep dives), push with follow-ups, then give me a model answer and a scored critique. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 34. Chat / messaging system

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Chat / messaging system" (Classic Design Problems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Act as the interviewer and run a 45-minute mock system design interview for this problem. Ask clarifying questions back, let me drive the design (requirements, estimates, API, data model, high-level design, deep dives), push with follow-ups, then give me a model answer and a scored critique. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 35. Notification system

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Notification system" (Classic Design Problems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Act as the interviewer and run a 45-minute mock system design interview for this problem. Ask clarifying questions back, let me drive the design (requirements, estimates, API, data model, high-level design, deep dives), push with follow-ups, then give me a model answer and a scored critique. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 36. Web crawler

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Web crawler" (Classic Design Problems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Act as the interviewer and run a 45-minute mock system design interview for this problem. Ask clarifying questions back, let me drive the design (requirements, estimates, API, data model, high-level design, deep dives), push with follow-ups, then give me a model answer and a scored critique. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 37. Distributed key-value store

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Distributed key-value store" (Classic Design Problems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Act as the interviewer and run a 45-minute mock system design interview for this problem. Ask clarifying questions back, let me drive the design (requirements, estimates, API, data model, high-level design, deep dives), push with follow-ups, then give me a model answer and a scored critique. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```

### 38. Typeahead / autocomplete

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "Typeahead / autocomplete" (Classic Design Problems, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Act as the interviewer and run a 45-minute mock system design interview for this problem. Ask clarifying questions back, let me drive the design (requirements, estimates, API, data model, high-level design, deep dives), push with follow-ups, then give me a model answer and a scored critique. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```


## Practice Milestones

### 39. 5 timed mock general system design sessions

```text
You are an expert tutor and senior interviewer. Teach me everything I need to know about "5 timed mock general system design sessions" (Practice Milestones, part of General System Design (HLD & LLD)) and make me interview-ready on it. About me: I'm a Senior AI/ML Engineer with 7.5+ years of experience at Jeppesen ForeFlight, Boeing and Honeywell (production ML, recommender systems, computer vision, agentic AI, LLMs, Databricks/PySpark). I haven't interviewed in over 5 years and I'm preparing for AI Engineer, ML Engineer and Data Scientist interviews. Start from the fundamentals and build up to senior-level depth. Act as my interviewer for this milestone. Run it as a realistic, timed exercise, let me do the work, then give me a scored, specific critique and what to practise next. Then cover the most common interview questions on this topic with strong model answers, typical follow-ups and mistakes to avoid. Finally, quiz me one question at a time, wait for my answer, and give honest feedback. Finish with a short checklist I can use to confirm I'm ready to mark this topic as Ready.
```
