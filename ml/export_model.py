import joblib
import json
import os

MODEL_FILE = os.path.join(
    os.path.dirname(__file__),
    "career_model.pkl"
)

OUTPUT_FILE = os.path.join(
    os.path.dirname(__file__),
    "career_model.json"
)

model = joblib.load(MODEL_FILE)

tfidf = model.named_steps["tfidf"]
classifier = model.named_steps["classifier"]

data = {
    "classes": classifier.classes_.tolist(),

    "vocabulary": tfidf.vocabulary_,

    "idf": tfidf.idf_.tolist(),

    "coefficients": classifier.coef_.tolist(),

    "intercept": classifier.intercept_.tolist(),

    "ngram_range": list(tfidf.ngram_range),

    "norm": tfidf.norm,

    "use_idf": tfidf.use_idf,

    "smooth_idf": tfidf.smooth_idf,

    "sublinear_tf": tfidf.sublinear_tf
}

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        data,
        file,
        ensure_ascii=False,
        separators=(",", ":")
    )

print("✅ Model exported successfully!")
print("📁 Output:", OUTPUT_FILE)
print("🎯 Classes:", len(data["classes"]))
print("🧠 Features:", len(data["vocabulary"]))