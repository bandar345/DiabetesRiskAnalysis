"""Metric helpers shared by training and comparison."""
import numpy as np
from sklearn.metrics import accuracy_score, f1_score, recall_score, roc_auc_score

LABELS = ["no_diabetes", "prediabetes", "diabetes"]


def score(y_true, y_pred, labels=None, y_proba=None):
    """Return macro F1, accuracy (recorded only, never used to pick a model), per-class recall, and optional macro OvR ROC AUC."""
    labels = labels or LABELS
    macro = f1_score(y_true, y_pred, labels=labels, average="macro", zero_division=0)
    recalls = recall_score(y_true, y_pred, labels=labels, average=None, zero_division=0)
    out = {"macro_f1": float(macro), "accuracy": float(accuracy_score(y_true, y_pred))}
    out.update({f"recall_{lab}": float(r) for lab, r in zip(labels, recalls)})
    if y_proba is not None:
        order = np.argsort(labels)
        sorted_labels = [labels[i] for i in order]
        sorted_proba = np.asarray(y_proba, dtype=float)[:, order]
        out["roc_auc_ovr"] = float(
            roc_auc_score(
                y_true,
                sorted_proba,
                labels=sorted_labels,
                multi_class="ovr",
                average="macro",
            )
        )
    return out
