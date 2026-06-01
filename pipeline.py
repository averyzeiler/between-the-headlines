import newspaper
from newspaper import Article

'''
Article class attributes:
- source_url: The URL of the source website which owns the article.
- url: The URL of the article, formatted properly.
- text: The main text content of the article.
- summary: A summary of the article, generated using NLP techniques.
Headline/media metadata:
    - title: The title of the article.
    - top_img: The URL of the 'best' image associated with the article.
    - imgs: A list of all image URLs found in the article.
    - movies: A list of all video URLs found in the article.
    - authors: A list of authors of the article.
    - publish_date: The date when the article was published.
Keywords and tags:
    - keywords: A list of keywords extracted from the article, NLP-style.
    - meta_keywords: A list of meta keywords extracted from the article.
    - tags: A list of tags associated with the article.
    - meta_description: Description of the article, extracted from the HTML meta tags.
Article class methods:
- download(): Downloads the article content from the URL.
- parse(): Parses the downloaded content to extract the title, text, authors, and publish date.
- is_valid_url(): Checks if the provided URL is valid and can be processed by the Article class.
- nlp(): Performs natural language processing on the article text, such as keyword extraction and summarization.
'''

'''
There is no built-in attribute or method to store or extract hyperlinks from within the article content itself.

However, I did find that the underlying ContentExtractor class (which Article uses) has a helper method called _get_urls() in extractors.py that can extract URLs from a document, but this is never called within the Article class during parsing. This method extracts all <a> tag hrefs from the DOM but is not exposed as part of the Article API.

If you need to extract hyperlinks from article content, you would need to either:

1. Manually implement this by parsing article.clean_doc or article.clean_top_node
2. Create a custom method that leverages the unexposed _get_urls() method from the extractor
3. Consider a feature request to add this functionality to the library
'''
# article is an object of class Article
def fetch_data(article):
    if not article.is_valid_url():
        raise ValueError(f"Invalid URL: {article.url}") 
    article.download()
    article.parse()
    return article.text