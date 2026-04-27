import pytest
import pandas as pd
from src.visualization.plotly_charts import create_plotly_charts
from src.visualization.seaborn_charts import create_seaborn_charts

def test_create_plotly_chart():
    # Sample data for testing
    sample_data = pd.DataFrame({
        'player_name': ['Player1', 'Player2'],
        'game_id': [1, 2],
        'goals': [10, 15],
        'assists': [5, 7],
        'minutes_played': [90, 90]
    })
    
    # Test if the function returns a plotly figure
    fig = create_plotly_charts(sample_data)
    assert fig is not None
    assert 'data' in fig
    assert 'layout' in fig

def test_create_seaborn_chart():
    # Sample data for testing
    sample_data = pd.DataFrame({
        'player_name': ['Player1', 'Player2'],
        'goals': [10, 15],
        'assists': [5, 7]
    })
    
    # Test if the function returns a matplotlib figure
    fig = create_seaborn_charts(sample_data)
    assert fig is not None
    assert hasattr(fig, 'axes')  # Check if the figure has axes

# Additional tests can be added as needed for more visualization functions.