
import pandas as pd
from nltk.sentiment.vader import SentimentIntensityAnalyzer


# =========================================
# SENTIMENT ANALYSIS FUNCTION

def sepposnegcom(comment_file):

    # =========================================
    # READ COMMENTS CSV

    dataset = pd.read_csv(
        comment_file,
        encoding_errors="ignore"
    )

    # Remove empty comments
    dataset = dataset.dropna(subset=["Comment"])

    # =========================================
    # LOAD VADER SENTIMENT ANALYZER

    analyser = SentimentIntensityAnalyzer()

    # =========================================
    # FUNCTION TO CLASSIFY SENTIMENT


    def get_sentiment(comment):

        # Convert comment to string
        comment = str(comment)

        # Get sentiment scores
        score = analyser.polarity_scores(comment)

        compound = score["compound"]

        # Positive comment
        if compound >= 0.05:
            return "Positive"

        # Negative comment
        elif compound <= -0.05:
            return "Negative"

        # Neutral comment
        else:
            return "Neutral"

    # =========================================
    # APPLY SENTIMENT ANALYSIS

    dataset["Sentiment"] = dataset["Comment"].apply(
        get_sentiment
    )

    # =========================================
    # FILTER POSITIVE COMMENTS

    positive_comments = dataset[
        dataset["Sentiment"] == "Positive"
    ]

   
    # FILTER NEGATIVE COMMENTS
    

    negative_comments = dataset[
        dataset["Sentiment"] == "Negative"
    ]

   
    # SAVE CSV FILES
    

    positive_comments.to_csv(
        "Positive Comments.csv",
        index=False
    )

    negative_comments.to_csv(
        "Negative Comments.csv",
        index=False
    )

    # COUNT COMMENTS
    

    video_positive_comments = (
        str(len(positive_comments)) + " Comments"
    )

    video_negative_comments = (
        str(len(negative_comments)) + " Comments"
    )


    # RETURN RESULTS

    return (
        positive_comments,
        negative_comments,
        video_positive_comments,
        video_negative_comments
    )