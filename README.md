# Poker Decision Auditor

A Python project that uses OpenAI's API to analyze poker hands and generate automated strategic feedback.

## Project Goal

The purpose of this project is to explore how Large Language Models (LLMs) can be integrated into a data pipeline to process poker hand histories and generate AI-assisted analysis.

This project is part of my transition into AI Engineering, focusing on:

* Python
* Pandas
* OpenAI API
* Prompt Engineering
* Data Pipelines
* Git and GitHub

## Current Features

* Load poker hand data from CSV files
* Transform hand records into structured prompts
* Send prompts to OpenAI models
* Receive AI-generated analysis
* Store results in a new CSV column

## Tech Stack

* Python
* Pandas
* OpenAI API
* python-dotenv
* Git
* GitHub

## Project Workflow

CSV Data
→ Pandas DataFrame
→ Prompt Generation
→ OpenAI API
→ AI Analysis
→ Enriched CSV Output

## Current Limitations

The current version provides limited strategic value because the dataset lacks important poker context such as:

* Effective stacks
* Bet sizing
* Detailed action history
* Number of players
* Opponent information

Future versions may incorporate raw hand-history text files to provide richer context and improve analysis quality.

## Learning Objectives

This project was created to practice:

* Data processing
* API integrations
* LLM workflows
* Automation pipelines
* Software development best practices

## Author

Orlando Reyes
