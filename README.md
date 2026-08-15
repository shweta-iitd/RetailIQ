# RetailIQ – AI-Powered Retail Sales Analytics Assistant

RetailIQ is a Streamlit-based AI analytics assistant that allows users to query retail sales data using natural language.

## Features

- Converts natural-language questions into SQL using the Gemini API
- Executes generated SQL queries on a SQLite database
- Provides interactive data visualizations using Plotly
- Analyzes product performance, revenue trends, and customer behavior
- Uses Python, Pandas, SQLite and Streamlit

## Tech Stack

- Python
- Streamlit
- Gemini API
- SQLite
- Pandas
- Plotly

## Architecture

User Question  
↓  
Gemini API  
↓  
SQL Query  
↓  
SQLite Database  
↓  
Query Results  
↓  
Interactive Visualization

## Example Questions

- Which are the top 5 products by revenue?
- Which country generated the highest revenue?
- What are the top 10 products by quantity sold?
- Show revenue trends over time.
- Who are the top customers by spending?

## Dataset

This project uses the UCI Online Retail dataset.

Download the dataset from the UCI Machine Learning Repository and place `Online Retail.xlsx` inside the `data/` folder.

## Setup

Install the required dependencies:

```bash
pip install -r requirements.txt