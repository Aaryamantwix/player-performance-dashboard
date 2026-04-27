import unittest
import pandas as pd
from src.processing.clean import clean_data
from src.processing.features import create_features

class TestProcessing(unittest.TestCase):

    def test_clean_data(self):
        # Example input data
        raw_data = pd.DataFrame({
            'player_id': [1, 2, 3],
            'name': ['Player A', 'Player B', None],
            'age': [25, None, 30],
            'goals': [10, 5, 15]
        })
        
        cleaned_data = clean_data(raw_data)
        
        # Check if the cleaned data has no missing values
        self.assertFalse(cleaned_data.isnull().values.any())
        
        # Check if the correct number of players is retained
        self.assertEqual(len(cleaned_data), 3)

    def test_create_features(self):
        # Example cleaned data
        cleaned_data = pd.DataFrame({
            'player_id': [1, 2, 3],
            'goals': [10, 5, 15],
            'assists': [5, 2, 3]
        })
        
        features_data = create_features(cleaned_data)
        
        # Check if new features are created correctly
        self.assertIn('goal_contribution', features_data.columns)
        self.assertEqual(features_data['goal_contribution'][0], 15)  # goals + assists for player 1

if __name__ == '__main__':
    unittest.main()