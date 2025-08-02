import pandas as pd
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from gensim import corpora, models
import gensim

# Download necessary NLTK data (only needs to be done once)
try:
    stopwords.words('english')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.word_tokenize("example")
except LookupError:
    nltk.download('punkt')


def preprocess_text(text):
    """
    Preprocesses the text by removing stop words and tokenizing.
    """
    stop_words = set(stopwords.words('english'))
    tokens = nltk.word_tokenize(text.lower())
    tokens = [token for token in tokens if token.isalpha() and token not in stop_words]
    return tokens

def create_topic_model(texts, num_topics=5):
    """
    Creates a topic model using LDA.
    """
    processed_texts = [preprocess_text(text) for text in texts]
    dictionary = corpora.Dictionary(processed_texts)
    corpus = [dictionary.doc2bow(text) for text in processed_texts]
    lda_model = gensim.models.LdaModel(corpus, num_topics=num_topics, id2word=dictionary, passes=15)
    return lda_model, dictionary, corpus

def analyze_topic_distribution(lda_model, corpus):
    """
    Analyzes the distribution of topics across the corpus.
    """
    topic_distributions = []
    for doc in corpus:
        topic_dist = lda_model.get_document_topics(doc)
        topic_distributions.append(topic_dist)
    return topic_distributions

def main():
    """
    Main function to demonstrate topic modeling on synthetic news data.
    """
    # Synthetic news data
    data = {'source': ['SourceA', 'SourceA', 'SourceB', 'SourceB'],
            'article': [
                "The economy is growing rapidly, with strong job creation and rising wages.",
                "New economic policies are boosting investment and innovation.",
                "The economy faces challenges due to inflation and supply chain disruptions.",
                "Inflation is a major concern for consumers and businesses alike."
            ]}
    df = pd.DataFrame(data)

    # Group articles by source
    grouped = df.groupby('source')['article'].apply(list)

    # Perform topic modeling for each source
    topic_models = {}
    for source, articles in grouped.items():
        print(f"Topic Modeling for {source}:")
        lda_model, dictionary, corpus = create_topic_model(articles, num_topics=2)
        topic_models[source] = {'model': lda_model, 'dictionary': dictionary, 'corpus': corpus}

        # Print topics
        for topic_id in range(lda_model.num_topics):
            print(f"  Topic {topic_id}: {lda_model.print_topic(topic_id)}")

        topic_distributions = analyze_topic_distribution(lda_model, corpus)

        print(f"Topic Distributions for {source}:")
        for i, dist in enumerate(topic_distributions):
            print(f"  Article {i+1}: {dist}")

if __name__ == "__main__":
    main()