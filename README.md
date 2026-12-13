# Yash Maheshwari

I build tools for people working with AI agents. The part that interests me is what happens after you hand an agent a task. How do you see where it got stuck, check the evidence behind its answer, or send a change back to the right place?

I study computer science at Manipal University Jaipur. Away from the keyboard, I follow Formula 1 and MotoGP.

[Portfolio](https://yashmaheshwari.is-a.dev) · [LinkedIn](https://linkedin.com/in/yash-maheshwari-3b891a307) · [X](https://x.com/YashMah11) · [Email](mailto:yashmaheshwari8983@gmail.com)

## What I’m building · [Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator)

Orchestrator is a desktop workspace for running several coding agents on the same project. Each task gets a branch and an isolated Git worktree. I can open one board and see which agent is working, which needs an answer, and which pull request is ready to merge.

The interesting part is the feedback loop. If a test fails or a reviewer requests a change, that feedback goes back to the agent responsible for the branch. I can follow the fix in the same session instead of reconstructing the task from a CI log, a review thread, and a terminal.

[![Orchestrator sessions grouped by Working, Needs you, In review, and Ready to merge](assets/orchestrator-board.jpg)](https://github.com/OrchestratorInc/agent-orchestrator)

## Selected projects

### [Gatewise](https://github.com/ApexYash11/Gatewise) · Tracing a pull-request decision

Gatewise takes the context of a pull request and asks a model a set of versioned questions. The model returns typed answers, and application policy uses them to plan an engineering action. In the dashboard, a reviewer can open a decision and see which questions were asked, in what order, and how the model answered each one.

![Gatewise dashboard showing the decision path from pull-request context through risk and proposed actions](assets/gatewise-decision.webp)

**Under the hood:** Python, FastAPI, Pydantic, SQLAlchemy.

### [Jasper Finance](https://github.com/ApexYash11/jasper) · Financial research from the terminal

A financial question can take several research steps to answer. Jasper turns the question into a plan, calls tools to gather evidence, and brings the results together in a report. Reports persist across sessions, so you can come back to an earlier result and export it as PDF or HTML. There’s also a Python API for running the same workflow from a notebook.

![Jasper terminal showing a research plan and financial report for a question about Amazon](assets/jasper-session.webp)

**Under the hood:** Python, LangGraph, FastAPI, Docker.

### [ClaimWise](https://github.com/ApexYash11/Claimwise) · Asking questions of an insurance policy

ClaimWise lets someone upload a policy and ask about its contents. It embeds the document, retrieves passages relevant to the question, then reranks the candidates before extracting an answer. Alongside document chat, its policy analysis provides a breakdown of the document and a claim-readiness score.

![ClaimWise workflow diagram showing how a policy and a question lead to retrieved passages, ranked matches, and an extracted answer](assets/claimwise-workflow.svg)

**Under the hood:** Python, FastAPI, PostgreSQL, Next.js.

## Engineering experience

**WSP · AI Intern** (July 2026 – present, Bengaluru)  
I work on backend services and LLM workflows for engineering tools.

**Orydle · Software Engineer Intern** (January – April 2026)  
I built FastAPI and PostgreSQL services for ingesting GitHub repositories and searching code by meaning. I also worked on distributed WebSocket workflows with checkpointing. The work improved throughput by 30% and reduced external LLM costs by 25%.

**DevX · AI/ML Intern** (December 2025 – January 2026)  
I built forecasting systems with SARIMAX and scikit-learn and served predictions through asynchronous FastAPI pipelines. The work improved prediction accuracy by 70% and reduced preprocessing time by 40%.

## Education and open source

**Manipal University Jaipur** · B.Tech in Computer Science and Engineering, Data Science specialization · Class of 2027.

My open-source work includes [Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator), NVIDIA, and [Cognee](https://github.com/ApexYash11/cognee).
