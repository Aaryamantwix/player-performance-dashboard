import os
from pathlib import Path

from flask import Flask, render_template_string, request
from src.data.transfermarkt_client import TransfermarktClient
from src.data.loaders import load_data
from src.visualization.plotly_charts import create_plotly_charts
from src.clustering.kmeans_cluster import KMeansCluster
from src.processing.clean import clean_data
from src.processing.features import create_features

app = Flask(__name__)

@app.route('/')
def index():
    api_url = os.getenv('TRANSFERMARKT_API_URL')
    use_api = bool(api_url)
    client = TransfermarktClient(api_url) if use_api else None
    csv_path = Path(__file__).resolve().parents[2] / 'notebooks' / 'appearances.csv'

    player_data = load_data(api_client=client, csv_path=csv_path, use_api=use_api)
    cleaned_data = clean_data(player_data)
    player_query = request.args.get('player', '').strip()

    filtered_data = cleaned_data
    if player_query and 'player_name' in cleaned_data.columns:
        filtered_data = cleaned_data[
            cleaned_data['player_name'].astype(str).str.contains(player_query, case=False, na=False)
        ]

    if filtered_data.empty:
        filtered_data = cleaned_data.head(0).copy()

    features = create_features(filtered_data)

    cluster_features = [col for col in ['goal_per_game', 'assist_per_game', 'minutes_per_match'] if col in features.columns]
    kmeans = KMeansCluster(n_clusters=5)
    clusters = kmeans.cluster_players(features, feature_columns=cluster_features or None)
    if len(clusters) == len(features) and len(features) > 0:
        features = features.copy()
        features['Cluster'] = clusters

    plotly_html = create_plotly_charts(features).to_html(full_html=False, include_plotlyjs='cdn')

    return render_template_string(
        """
        <html>
            <head>
                <title>Player Performance Dashboard</title>
                <style>
                    body { font-family: Segoe UI, sans-serif; margin: 24px; }
                    form { display: flex; gap: 8px; margin-bottom: 12px; }
                    input[type=text] { min-width: 320px; padding: 8px; }
                    button, a { padding: 8px 12px; }
                    .meta { color: #555; }
                </style>
            </head>
            <body>
                <h1>Player Performance Dashboard</h1>
                <form method="get" action="/">
                    <input type="text" name="player" value="{{ selected_player }}" placeholder="Filter by player name (e.g., Messi, Haaland)" />
                    <button type="submit">Apply Filter</button>
                    <a href="/">Clear</a>
                </form>
                {% if selected_player %}
                <p class="meta">Showing results for name containing: <strong>{{ selected_player }}</strong></p>
                {% endif %}
                <p>Data source: {{ data_source }}</p>
                <div>{{ plotly_html|safe }}</div>
                <p>Rows loaded: {{ rows }}</p>
            </body>
        </html>
        """,
        plotly_html=plotly_html,
        rows=len(features),
        selected_player=player_query,
        data_source='Transfermarkt API' if use_api else 'CSV fallback',
    )

if __name__ == '__main__':
    app.run(debug=True)