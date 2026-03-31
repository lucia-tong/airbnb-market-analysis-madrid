# generación de datos de prueba
import pandas as pd
import numpy as np

np.random.seed(42)
n = 500

# simular estructura de los 5 archivos parquet
barrios = ["Centro", "Salamanca", "Chamberí", "Arganzuela", "Tetuán", "Retiro", "Latina"]
politicas = ["flexible", "moderate", "strict_14_with_grace_period", "super_strict_30"]
room_types = ["entire_home", "private_room", "shared_room"]

# conditions
df_conditions = pd.DataFrame({
    "id": range(n),
    "price": np.random.choice(
        np.concatenate([np.random.uniform(30, 80, 200), np.random.uniform(80, 200, 250), np.random.uniform(200, 400, 50)]),
        n, replace=False
    ),
    "minimum_nights": np.random.choice([1, 2, 3, 5, 7, 14], n),
    "maximum_nights": np.random.choice([30, 90, 180, 365], n),
    "cancellation_policy": np.random.choice(politicas, n, p=[0.32, 0.31, 0.35, 0.02]),
    "require_guest_profile_picture": np.random.randint(0, 2, n),
    "require_guest_phone_verification": np.random.randint(0, 2, n),
})

# location
df_location = pd.DataFrame({
    "id": range(n),
    "neighbourhood_group": np.random.choice(barrios, n, p=[0.47, 0.13, 0.12, 0.11, 0.08, 0.05, 0.04]),
    "latitude": np.random.uniform(40.38, 40.50, n),
    "longitude": np.random.uniform(-3.80, -3.60, n),
    "dist_km_sol": np.random.uniform(0.3, 12.0, n),
    "dist_km_airport": np.random.uniform(8.0, 25.0, n),
})

# property
df_property = pd.DataFrame({
    "id": range(n),
    "property_type": np.random.choice(["apartment", "house", "loft", "studio"], n, p=[0.70, 0.15, 0.10, 0.05]),
    "room_type": np.random.choice(room_types, n, p=[0.55, 0.40, 0.05]),
    "accommodates": np.random.choice([1, 2, 3, 4, 5, 6], n),
    "bathrooms": np.random.choice([1.0, 1.5, 2.0, 2.5], n, p=[0.55, 0.15, 0.25, 0.05]),
    "bedrooms": np.random.choice([1.0, 2.0, 3.0], n, p=[0.50, 0.35, 0.15]),
    "amenities_wifi_internet": np.random.randint(0, 2, n),
    "amenities_tv": np.random.randint(0, 2, n),
    "amenities_air_conditioning": np.random.randint(0, 2, n),
    "amenities_heating": np.random.randint(0, 2, n),
    "amenities_kitchen": np.random.randint(0, 2, n),
})

# reviews
df_reviews = pd.DataFrame({
    "id": range(n),
    "number_of_reviews": np.random.randint(0, 200, n),
    "review_scores_rating": np.random.uniform(70, 100, n).round(1),
    "review_scores_cleanliness": np.random.uniform(7, 10, n).round(1),
    "review_scores_location": np.random.uniform(7, 10, n).round(1),
    "review_scores_value": np.random.uniform(7, 10, n).round(1),
    "reviews_per_month": np.random.uniform(0.1, 5.0, n).round(2),
})

# host
df_host = pd.DataFrame({
    "id": range(n),
    "host_is_superhost": np.random.choice([0, 1], n, p=[0.75, 0.25]),
    "host_response_rate": np.random.choice([80, 90, 95, 100, None], n),
    "host_identity_verified": np.random.randint(0, 2, n),
    "calculated_host_listings_count": np.random.randint(1, 30, n),
    "host_seniority": np.random.randint(100, 4000, n),
})

# guardar
df_conditions.to_parquet("airbnb_madrid_conditions.parquet", index=False)
df_location.to_parquet("airbnb_madrid_location.parquet", index=False)
df_property.to_parquet("airbnb_madrid_property.parquet", index=False)
df_reviews.to_parquet("airbnb_madrid_reviews.parquet", index=False)
df_host.to_parquet("airbnb_madrid_host.parquet", index=False)

print("datos de prueba generados: 500 propiedades simuladas")
