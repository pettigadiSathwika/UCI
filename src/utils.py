import joblib

def save_model(model):

    joblib.dump(
        model,
        "models/decision_tree.pkl"
    )


def load_model():

    return joblib.load(
        "models/decision_tree.pkl"
    )