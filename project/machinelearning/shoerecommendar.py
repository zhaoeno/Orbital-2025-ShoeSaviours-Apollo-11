from sklearn.neighbors import NearestNeighbors
from .encoder_shoe import encode_filters, encode_shoe
import numpy as np
from collections import Counter

#Recommended  
def recommend_shoes(shoes, history_dict, top_k=5):
    #When there are absolutely no filter history yet for new usersss
    if not history_dict:
        return shoes[:top_k]

    #Define the weights tell you how important one critieria is   
    #Clearly the price and audience is quite important   
    #Audience is most important 
    #Will edit the price better in milestone 3 not working the best yet 
    weights_dict = {
        'price': 20.0,
        'size': 5.0,
        'condition': 2.0,
        'shoe_type': 2.0,
        'audience': 50.0
    }

    #Encode shoe features into vectors  
    shoe_vectors = []
    for shoe in shoes:
        encoded = encode_shoe(shoe)
        vector = []
        for crit in weights_dict:
            val = encoded[crit]
            vector.append((val if val is not None else 0)*weights_dict[crit])
        shoe_vectors.append(vector)
    shoe_vectors = np.array(shoe_vectors)

    #Same thing for filter history  
    #But now we also repeat filters if user clicked similar filters many times  
    filter_counts = Counter(tuple(f.items()) for f in history_dict)
    history_vectors = []
    for f in history_dict:
        encoded = encode_filters(f)
        vector = []
        for crit in weights_dict:
            val = encoded[crit]
            vector.append((val if val is not None else 0)*weights_dict[crit])
        count = filter_counts[tuple(f.items())]
        history_vectors.extend([vector]*count)  #Repeat the vector based on how often it shows up
    history_vectors = np.array(history_vectors)

    #Compute the mean vector of user history filters (filters that best fit personality)  
    mean_history_vector = np.mean(history_vectors, axis=0)

    #If keep appearing exact match, try to return that shoe  
    for shoe, vector in zip(shoes, shoe_vectors):
        if np.allclose(vector, mean_history_vector, atol=0.01):
            return [shoe] + [s for s in shoes if s != shoe][:top_k - 1]

    #Adjust n_neighbours if fewer shoes than top_K  
    n_neighbors = min(top_k, len(shoes))

    if n_neighbors == 0:
        return []

    #FitNearestNeighbours on shoe vectors noww  
    nbrs = NearestNeighbors(n_neighbors=n_neighbors, metric='euclidean').fit(shoe_vectors)

    #Query shoes closest to mean history vector  
    _, indices = nbrs.kneighbors(mean_history_vector.reshape(1, -1), n_neighbors=n_neighbors)

    #Select top_k shoes that is closest to user's preference
    recommended = [shoes[i] for i in indices.flatten()]
    
    return recommended



