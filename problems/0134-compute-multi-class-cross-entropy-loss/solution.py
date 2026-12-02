import numpy as np

def compute_cross_entropy_loss(predicted_probs: np.ndarray, true_labels: np.ndarray, epsilon = 1e-15) -> float:
    # Your code here
    n_samples = predicted_probs.shape[0]
    cliped_prob = np.clip(predicted_probs, epsilon, 1.0)

    if true_labels.ndim == 2:
        return float(-np.sum(true_labels * np.log(cliped_prob))/n_samples)
    true_probs = cliped_prob[np.arange(n_samples), true_labels]
    return float(-np.mean(np.log(true_probs)))