import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
warnings.filterwarnings('ignore')

class DataPreprocessor:
    def __init__(self, df):
        self.df = df.copy()
        self.label_encoders = {}
        self.scaler = MinMaxScaler()
        self.feature_columns = None

    def convert_ratings_to_numbers(self):
        rating_mapping = {'Excellent':5.0,'Very Good':4.0,'Good':3.0,'Average':2.0,'Poor':1.0,'Terrible':0.5}
        if 'Author_Rating' in self.df.columns and self.df['Author_Rating'].dtype=='object':
            self.df['Author_Rating'] = self.df['Author_Rating'].map(rating_mapping).fillna(3.0)
        if 'Book_average_rating' in self.df.columns and self.df['Book_average_rating'].dtype=='object':
            self.df['Book_average_rating'] = self.df['Book_average_rating'].map(rating_mapping).fillna(3.5)
        return self.df

    def handle_missing_values(self):
        numerical_columns = ['Publishing Year','Author_Rating','Book_average_rating','Book_ratings_count','sale price','sales rank','units sold','gross sales','publisher revenue']
        for col in numerical_columns:
            if col in self.df.columns:
                self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
                if self.df[col].isnull().any():
                    median_val = self.df[col].median()
                    self.df[col].fillna(0 if pd.isna(median_val) else median_val, inplace=True)
        return self.df

    def encode_categories(self):
        categorical_columns = ['Book Name','Author','language_code','genre','Publisher']
        for col in categorical_columns:
            if col in self.df.columns:
                le = LabelEncoder()
                self.df[col+'_encoded'] = le.fit_transform(self.df[col].astype(str))
                self.label_encoders[col] = le
        return self.df

    def normalize_features(self, X):
        numeric_cols = X.select_dtypes(include=[np.number]).columns
        X_scaled = self.scaler.fit_transform(X[numeric_cols])
        X_scaled_df = pd.DataFrame(X_scaled, columns=numeric_cols, index=X.index)
        for col in numeric_cols:
            X[col] = X_scaled_df[col]
        return X

    def create_features(self):
        if 'Publishing Year' in self.df.columns:
            self.df['Book_Age'] = 2024 - self.df['Publishing Year']
        if 'gross sales' in self.df.columns and 'units sold' in self.df.columns:
            self.df['revenue_per_book'] = self.df['gross sales'] / (self.df['units sold'] + 1)
        if 'sale price' in self.df.columns and 'Book_average_rating' in self.df.columns:
            self.df['price_rating_ratio'] = self.df['sale price'] / (self.df['Book_average_rating'] + 0.01)
        if 'Book_ratings_count' in self.df.columns and 'Book_average_rating' in self.df.columns:
            self.df['popularity_score'] = self.df['Book_ratings_count'] * self.df['Book_average_rating']
        return self.df

    def prepare_features(self, target_column='units sold'):
        self.feature_columns = ['Publishing Year','Author_Rating','Book_average_rating','Book_ratings_count','sale price','sales rank','Book_Age','revenue_per_book','price_rating_ratio','popularity_score','Book Name_encoded','Author_encoded','language_code_encoded','genre_encoded','Publisher_encoded']
        available_features = [col for col in self.feature_columns if col in self.df.columns]
        self.feature_columns = available_features
        X = self.df[available_features].copy()
        y = self.df[target_column] if target_column in self.df.columns else None
        X = self.normalize_features(X)
        return X, y


class DemandForecastingModel:
    def __init__(self):
        self.models = {
            'Random Forest': RandomForestRegressor(n_estimators=100,max_depth=15,min_samples_split=5,min_samples_leaf=2,random_state=42,n_jobs=-1),
            'Gradient Boosting': GradientBoostingRegressor(n_estimators=100,max_depth=5,learning_rate=0.1,random_state=42)
        }
        self.best_model = None
        self.best_model_name = None
        self.feature_columns = None
        self.results = {}

    def train_and_evaluate(self, X, y):
        self.feature_columns = X.columns.tolist()
        X = X.fillna(0)
        y = y.fillna(y.median())
        X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)
        for name, model in self.models.items():
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
            mae  = mean_absolute_error(y_test, y_pred)
            rmse = np.sqrt(mean_squared_error(y_test, y_pred))
            r2   = r2_score(y_test, y_pred)
            cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='r2')
            self.results[name] = {'model':model,'mae':mae,'rmse':rmse,'r2':r2,'cv_mean':cv_scores.mean(),'cv_std':cv_scores.std()}
        self.best_model_name = max(self.results, key=lambda x: self.results[x]['r2'])
        self.best_model = self.results[self.best_model_name]['model']
        return self.results

    def predict(self, features):
        if self.best_model is None:
            raise ValueError("Model not trained yet!")
        features = features[self.feature_columns].fillna(0)
        return self.best_model.predict(features)[0]


class InventoryRecommender:
    def __init__(self, low_stock_threshold=0.8, overstock_threshold=1.5):
        self.low_stock_threshold = low_stock_threshold
        self.overstock_threshold = overstock_threshold

    def generate_recommendations(self, df, predictions, current_stock=None):
        recommendations = []
        for i, (idx, row) in enumerate(df.iterrows()):
            book_name         = row['Book Name'] if 'Book Name' in row else f"Book_{i}"
            predicted_demand  = predictions[i] if i < len(predictions) else 0
            recommended_stock = int(predicted_demand * 1.2)
            current = current_stock[i] if current_stock is not None else (row['units sold'] if 'units sold' in row else 50)
            if current < recommended_stock * self.low_stock_threshold:
                action,order_qty,priority = "REORDER",  recommended_stock-current,"HIGH"
            elif current > recommended_stock * self.overstock_threshold:
                action,order_qty,priority = "CLEARANCE",0,                        "LOW"
            else:
                action,order_qty,priority = "OK",       0,                        "MEDIUM"
            recommendations.append({'Book Name':book_name,'Author':row.get('Author','Unknown'),'Genre':row.get('genre','Unknown'),'Current Stock':current,'Predicted Demand':round(predicted_demand,2),'Recommended Stock':recommended_stock,'Action':action,'Order Quantity':order_qty,'Priority':priority})
        recommendations_df = pd.DataFrame(recommendations)
        recommendations_df.to_csv('inventory_recommendations.csv', index=False)
        return recommendations_df
