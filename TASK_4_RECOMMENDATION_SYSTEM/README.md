
# Movie Recommendation System

## Project Overview
A content-based Movie Recommendation System developed using Python and Machine Learning as part of the CodSoft Artificial Intelligence Internship (Task 4).

The application recommends movies similar to a user's selected movie by analysing genres and descriptions.

## Features
- Interactive movie selection using Streamlit.
- Content-based movie recommendations.
- TF-IDF vectorisation for text feature extraction.
- Cosine similarity to calculate movie similarity.
- Displays the top 5 recommended movies.
- Shows movie genres and similarity scores.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Streamlit
- TF-IDF Vectorizer
- Cosine Similarity

## Project Structure

TASK_4_RECOMMENDATION_SYSTEM/
│
├── app.py
├── movies.csv
├── requirements.txt
└── README.md

## Installation

1. Clone the repository:

   git clone https://github.com/ostinmarshal-web/CODSOFT_TASKSNO.git

2. Navigate to the project folder:

   cd CODSOFT_TASKSNO/TASK_4_RECOMMENDATION_SYSTEM

3. Install the dependencies:

   pip install -r requirements.txt

4. Run the application:

   streamlit run app.py

## How It Works

1. Loads movie information from the CSV dataset.
2. Combines movie genres and descriptions.
3. Converts text into numerical vectors using TF-IDF.
4. Calculates similarity using cosine similarity.
5. Identifies the five most similar movies.
6. Displays recommendations through a Streamlit interface.

## Internship Details

Internship Provider: CodSoft

Internship Domain: Artificial Intelligence

Task Number: Task 2 – Movie Recommendation System

## Author

Ostin Marshal
