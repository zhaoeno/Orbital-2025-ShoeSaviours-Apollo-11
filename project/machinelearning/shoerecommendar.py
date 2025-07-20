from sklearn.neighbors import NearestNeighbors
from .encoder_shoe import encode_filters, encode_shoe
import numpy as np
from collections import Counter

def recommend_shoes(shoes, history_dict, top_k=5):
    if not history_dict:
        return shoes[:top_k]

    # ONly get audience based on filters.
    #If women filters for womens shoes only, she will only receive womens shoes
    preferred_audiences = set()
    for f in history_dict:
        aud = f.get("audience")
        if aud:
            preferred_audiences.add(aud)

    if preferred_audiences:
        filtered_shoes = [s for s in shoes if s.audience in preferred_audiences]
        if not filtered_shoes:
            #If dont have shoes for that audience, fallback call all shoes 
            filtered_shoes = shoes
    else:
        filtered_shoes = shoes

    weights = {
        'price': 20.0, #Generally important for cost savings
        'size': 50.0, #Important since shoe must match feet size of person 
        'condition': 5.0,
        'shoe_type': 5.0,
        'audience': 50.0 #Important since women are less intersted in mens shoes. etc 
    }

    #Shoe Type and audience are multi dimensional
    feature_lengths = {
        'price': 1, 
        'size': 1,
        'condition': 1,
        'shoe_type': 6, #One hot encoding 
        'audience': 4 #One hot encoding 
    }

    def apply_weights(encoded):
        weighted_vector = []
        idx = 0
        for feat in ['price', 'size', 'condition', 'shoe_type', 'audience']:
            length = feature_lengths[feat]
            weight = weights[feat]
            segment = encoded[idx : idx + length]
            weighted_segment = [v * weight for v in segment]
            weighted_vector.extend(weighted_segment)
            idx += length
        return weighted_vector

    shoe_vectors = []
    for shoe in filtered_shoes:
        encoded = encode_shoe(shoe)
        weighted = apply_weights(encoded)
        shoe_vectors.append(weighted)
    shoe_vectors = np.array(shoe_vectors)

    #If the filter is repeated, weight is increased 
    filter_counts = Counter(tuple(f.items()) for f in history_dict)

    history_vectors = []
    for f in history_dict:
        encoded = encode_filters(f)
        weighted = apply_weights(encoded)
        count = filter_counts[tuple(f.items())]
        history_vectors.extend([weighted] * count)
    history_vectors = np.array(history_vectors)

    mean_history_vector = np.mean(history_vectors, axis=0)

    n_neighbors = min(top_k, len(filtered_shoes))
    if n_neighbors == 0:
        return []

    nbrs = NearestNeighbors(n_neighbors=n_neighbors, metric='euclidean').fit(shoe_vectors)
    _, indices = nbrs.kneighbors(mean_history_vector.reshape(1, -1), n_neighbors=n_neighbors)

    recommended = [filtered_shoes[i] for i in indices.flatten()]
    return recommended




