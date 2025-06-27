from sklearn.neighbors import NearestNeighbors
from .encoder_shoe import encode_filters, encode_shoe
import numpy as np 

#Recommended
#Sort of working but forget to include in weighting..... recommendation super funny but still work
def recommend_shoes(shoes, history_dict, top_k=3):
    #fallback
    if not history_dict or not shoes:
        return shoes[:top_k]
    
    #Define the weights tell you how important one critieria is 
    #Clearly the price and gender is quite important 
    weights_dict = {
        'price': 3.0,
        'size':2.0,
        'condition': 1.0,
        'shoe_type': 1.0,
        'audience':3.0
    }
    
    # Encode shoe features into vectors
    shoe_vectors = []
    for shoe in shoes:
        encoded = encode_shoe(shoe)
        vector = []
        for crit in weights_dict:
            vector.append(encoded[crit]*weights_dict[crit])
        shoe_vectors.append(vector)
    shoe_vectors = np.array(shoe_vectors)

    #Same thing for filter history
    history_vectors = []
    for filter in history_dict:
        encoded = encode_filters(filter)
        vector = []
        for crit in weights_dict:
            vector.append(encoded[crit] * weights_dict[crit])
        history_vectors.append(vector)
    history_vectors = np.array(history_vectors)

    #Compute the mean vector of user history filters (filters that best fit personality)
    mean_history_vector = np.mean(history_vectors, axis=0)

    #FitNearestNeighbours on shoe vectors noww
    nbrs = NearestNeighbors(n_neighbors=top_k, metric='euclidean').fit(shoe_vectors)

    #Query shoes closest to mean history vector
    _, indices = nbrs.kneighbors(mean_history_vector.reshape(1, -1), n_neighbors=top_k)

    # Select top_k shoes
    recommended = [shoes[i] for i in indices.flatten()]

    return recommended



