# Kaggle Capstone Writeup: Soil Diagnosis Agent

**Track**: Agents for Good (Agriculture)

## 1. Problem Statement
Japanese farmers and agricultural workers often lack accessible tools to understand complex soil terminology. While comprehensive data exists in resources like the Japanese Soil Inventory, the highly technical language used makes it difficult for non-experts to interpret and apply this knowledge practically to their daily farming operations.

## 2. Solution
To bridge this gap, we developed the **Soil Diagnosis Agent**, an intelligent assistant built using ADK 2.0. This agent acts as a domain expert and translator, capable of explaining complex soil types and conditions in plain, accessible language.

## 3. Value
This project unlocks the value of public agricultural data. By making NARO's extensive public soil data accessible to non-experts, it empowers farmers with actionable insights, ultimately contributing to better crop management, resource optimization, and sustainable agricultural practices.

## 4. Architecture
The system is built on a modern, secure agent architecture:
- **ADK 2.0**: Provides the foundational framework and orchestration for the agent.
- **Agent Skills**: Extends the agent's knowledge to accurately interpret domain-specific Japanese soil terminology.
- **CONTEXT.md Security Rules**: Enforces strict operational boundaries and secure coding practices across the project.

## 5. Concepts Used
The development of this agent leveraged several advanced software engineering and security paradigms:
- **ADK 2.0**: For structured, scalable agent development.
- **Agent Skills with Progressive Disclosure**: Ensuring users receive information tailored to their understanding level without being overwhelmed by technical jargon.
- **STRIDE Threat Modeling**: Applied to proactively identify and mitigate potential security vulnerabilities within the agent's architecture.
- **TDD with pytest**: Test-driven development methodology used to ensure the reliability and accuracy of the agent's core logic.
- **CONTEXT.md Security Standards**: Custom security configurations governing agent behavior and data handling.

## 6. Data Source
**Japanese Soil Inventory (日本土壌インベントリー)**
Provided by NARO (National Agriculture and Food Research Organization).
