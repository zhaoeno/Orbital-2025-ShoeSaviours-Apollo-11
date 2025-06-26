from sklearn.neighbors import NearestNeighbors
from .encoder_shoe import encode_filters, encode_shoe
import numpy as np 

#Recommended
#Sort of working but forget to include in weighting..... recommendation super funny but still work
def recommend_shoes(shoes, history_dict, top_k=10):
    #fallback
    if not history_dict or not shoes:
        return shoes[:top_k]
    
    # Encode shoe features into vectors
    shoe_vectors = []
    for shoe in shoes:
        encoded = encode_shoe(shoe)
        vec = [
            encoded['price'],
            encoded['size'],
            encoded['size_system'],
            encoded['condition'],
            encoded['shoe_type'],
            encoded['audience']
        ]
        shoe_vectors.append(vec)
    shoe_vectors = np.array(shoe_vectors)

    # Convert user filter history to vectors
    history_vectors = []
    for filter in history_dict:
        encoded = encode_filters(filter)
        vec = [
            encoded['price'],
            encoded['size'],
            encoded['size_system'],
            encoded['condition'],
            encoded['shoe_type'],
            encoded['audience']
        ]
        history_vectors.append(vec)
    history_vectors = np.array(history_vectors)

    #FitNearestNeighbours 
    nbrs = NearestNeighbors(n_neighbors=1, metric='euclidean').fit(history_vectors)

    #For every shoe, find the 'distance' closest to user filter
    #List of indices user filter closest (don't need ignore, marked as '-')
    distances, _ = nbrs.kneighbors(shoe_vectors)

    # Sort shoes by ascending distance cause smaller distance == closer to user like
    sorted_indices = np.argsort(distances.flatten())

    # Select top_k shoes
    recommended = [shoes[i] for i in sorted_indices[:top_k]]

    return recommended



