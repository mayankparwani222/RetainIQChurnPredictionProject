from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, recall_score
    
def get_model(x_train,y_train,x_test,y_test):
    # Models
    models = {
        "Logistic": LogisticRegression(),
        "DecisionTree": DecisionTreeClassifier(max_depth=5),
        "RandomForest": RandomForestClassifier(n_estimators=100, max_depth=6)
    }

    best_model = None
    best_auc = 0

    for name, model in models.items():
        model.fit(x_train, y_train)
        y_prob = model.predict_proba(x_test)[:, 1]
        auc = roc_auc_score(y_test, y_prob)
        recall = recall_score(y_test, model.predict(x_test))
        print(name, "ROC-AUC:", auc, "Recall:", recall)

        if auc > best_auc:
            best_auc = auc
            best_model = model
    
    return best_model