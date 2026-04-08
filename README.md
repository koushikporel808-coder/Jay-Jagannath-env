---
title: Jay Jagannath Env
emoji: 🚀
colorFrom: yellow
colorTo: red
sdk: docker
app_port: 7860
pinned: false
---

# Jay Jagannath Machinery Rental Environment 🏗️

## 1. Project Description & Motivation
This environment simulates a real-world **Machinery Rental Management System** for "Jay Jagannath Rental Service" based in Durgapur. It is designed to help technicians and business owners automate rental quotes, inventory checks, and customer support using an AI Agent. 

[cite_start]The goal was to move beyond "toy" problems and build a tool that handles complex real-world logic, including **18% GST calculations**, bulk equipment ordering, and variable durations (days to years)[cite: 938, 939].

## [cite_start]2. Action & Observation Spaces [cite: 907, 942]
* **Action Space**: **Natural Language (Text)**. The agent receives a string input representing a customer query, such as "Give me the price for a mixer and pump for 15 days" or "Show me the product list".
* **Observation Space**: **Structured Natural Language (Text)**. The environment returns a response starting with "Jay Jagannath!" followed by precise mathematical calculations, inventory data, or conversational help.

## [cite_start]3. Tasks & Difficulty [cite: 962]
1.  **Easy (Inventory Check)**: Requesting the full list of available machinery. (Reward: 1.00).
2.  **Medium (Simple Calculation)**: Calculating the price for one machine for a specific number of days including GST. (Reward: 1.00).
3.  **Hard (Bulk Multi-Day Order)**: Calculating totals for multiple different machines over custom durations while filtering out price-noise from the input. (Reward: 0.50 per item + 1.00 total).

## [cite_start]4. Reward Function [cite: 807, 965]
* **1.00**: Perfect execution of a business task (Math or List).
* **0.50**: Correct identification and calculation of an individual machine within a bulk request.
* **0.40**: Successful LLM-based conversational response for general queries.

## [cite_start]5. Baseline Scores [cite: 907, 968]
* **Inventory Task**: 1.00
* **Single Calculation**: 1.00
* **Bulk Calculation (10 Items)**: 1.00

## [cite_start]6. Setup & Mandatory Variables [cite: 235, 578]
To run this environment, the following Secrets must be set in the Space Settings:
* [cite_start]`API_BASE_URL`: The LLM endpoint[cite: 235].
* [cite_start]`MODEL_NAME`: `Qwen/Qwen2.5-72B-Instruct` (or your active model)[cite: 235].
* [cite_start]`HF_TOKEN`: Your Hugging Face API Key[cite: 236].

**Admin:** Koushik  
[cite_start]**Deadline:** 8th April 2026, 11:59 PM IST