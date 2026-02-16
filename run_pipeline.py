from src.data_preprocessing import load_data, select_features
from src.model_training import find_optimal_clusters, train_kmeans
from src.visualization import visualize_clusters

data = load_data("data/raw/Mall_Customers.csv")
X = select_features(data)

find_optimal_clusters(X)

model, y_kmeans = train_kmeans(X)

visualize_clusters(X, y_kmeans)