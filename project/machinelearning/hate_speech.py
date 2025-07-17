import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegressionCV
import joblib

df = pd.read_csv("HateSpeechDatasetBalanced.csv")

#Features and labels
X = df["Content"] #Independent variable
y = df["Label"] #Dependent variable

#Split train-test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#Vectorise raw text for ML
#Model considers single words to 3-word phrases 
#Ignores terms that appear fewer than 5 times 
#Ignores terms thar appears more than 90% of documents (like the, a, and)
vectorizer = TfidfVectorizer(ngram_range=(1, 3), min_df=5, max_df=0.9)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = LogisticRegressionCV(cv=5, class_weight="balanced", max_iter=1000)
model.fit(X_train_vec, y_train)

#Dump the model and vectorizer in some pkl 
joblib.dump(model, "hate_speech_model.pkl")
joblib.dump(vectorizer, "hate_speech_vectorizer.pkl")