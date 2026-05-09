# Import Flask functions
from flask import Flask, render_template, request

# Import custom modules
import pyfile_web_scraping
import sentiment_analysis_youtube_comments

# Import pandas for reading CSV files
import pandas as pd


# Create Flask application
app = Flask(__name__)


# Home page route
@app.route("/")
def home():

    # Load main webpage
    return render_template('index.html')


# Route for scraping and sentiment analysis
@app.route('/scrap', methods=['POST'])
def scrap_comments():

    try:

        # Get YouTube URL from input form
        url = request.form.get('youtube url')

        # Scrape latest YouTube comments
        # (limited to around 500 comments inside scraping file)
        file_and_detail = pyfile_web_scraping.scrapfyt(url)

        # Perform sentiment analysis
        sentiment = sentiment_analysis_youtube_comments.sepposnegcom(
            "Full Comments.csv"
        )

        # Convert returned tuples into lists
        list_file_and_detail = list(file_and_detail)
        list_sentiment = list(sentiment)

        # Extract video information
        video_title = list_file_and_detail[1]
        video_owner = list_file_and_detail[2]
        video_comment_with_replies = list_file_and_detail[3]
        video_comment_without_replies = list_file_and_detail[4]

        # Extract sentiment information
        pos_comments_csv = list_sentiment[0]
        neg_comments_csv = list_sentiment[1]

        video_positive_comments = list_sentiment[2]
        video_negative_comments = list_sentiment[3]

        # Read positive comments CSV
        pos_comments_csv = pd.read_csv('Positive Comments.csv')

        # Read negative comments CSV
        neg_comments_csv = pd.read_csv('Negative Comments.csv')

        # Success message
        after_complete_message = (
            "Latest comments successfully analyzed"
        )

        # Send all results to frontend
        return render_template(

            "index.html",

            after_complete_message=after_complete_message,

            title=video_title,

            owner=video_owner,

            comment_w_replies=video_comment_with_replies,

            comment_wo_replies=video_comment_without_replies,

            positive_comment=video_positive_comments,

            negative_comment=video_negative_comments,

            pos_comments_csv=[pos_comments_csv.to_html(classes='table')],

            neg_comments_csv=[neg_comments_csv.to_html(classes='table')]
        )

    except Exception as e:

        # Show error message if anything fails
        return render_template(
            "index.html",
            after_complete_message=f"Error: {str(e)}"
        )


# Run Flask app
if __name__ == "__main__":

    app.run(debug=True)