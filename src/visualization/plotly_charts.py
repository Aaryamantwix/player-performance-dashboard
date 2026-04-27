from plotly import graph_objects as go
import pandas as pd


def _build_player_summary(data):
    frame = data.copy()
    if 'player_name' in frame.columns and 'game_id' in frame.columns:
        return (
            frame.groupby('player_name', as_index=False)
            .agg(
                matches=('game_id', 'count'),
                goals=('goals', 'sum') if 'goals' in frame.columns else ('game_id', 'count'),
                assists=('assists', 'sum') if 'assists' in frame.columns else ('game_id', 'count'),
                minutes_played=('minutes_played', 'sum') if 'minutes_played' in frame.columns else ('game_id', 'count'),
            )
        )
    return frame


def create_plotly_charts(data):
    frame = _build_player_summary(data)
    required = {'matches', 'goals', 'assists'}
    if not required.issubset(set(frame.columns)):
        numeric_cols = frame.select_dtypes(include='number').columns.tolist()
        fig = go.Figure()
        if numeric_cols:
            fig.add_trace(go.Histogram(x=frame[numeric_cols[0]], nbinsx=40, name=numeric_cols[0]))
            fig.update_layout(title=f'Distribution of {numeric_cols[0]}', template='plotly_white')
        return fig

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=frame['matches'],
            y=frame['goals'],
            mode='markers',
            name='Goals',
            marker=dict(size=10, color='blue', opacity=0.7),
            text=frame['player_name'] if 'player_name' in frame.columns else None,
        )
    )
    fig.add_trace(
        go.Scatter(
            x=frame['matches'],
            y=frame['assists'],
            mode='markers',
            name='Assists',
            marker=dict(size=10, color='green', opacity=0.7),
            text=frame['player_name'] if 'player_name' in frame.columns else None,
        )
    )
    if 'minutes_played' in frame.columns:
        fig.add_trace(
            go.Scatter(
                x=frame['matches'],
                y=frame['minutes_played'],
                mode='markers',
                name='Minutes',
                marker=dict(size=10, color='red', opacity=0.5),
                text=frame['player_name'] if 'player_name' in frame.columns else None,
            )
        )

    fig.update_layout(
        title='Player Performance Dashboard',
        xaxis_title='Matches Played',
        yaxis_title='Performance Metrics',
        legend=dict(x=0, y=1),
        template='plotly_white',
    )
    return fig

def plot_player_performance(player_stats):
    return create_plotly_charts(player_stats)


def plot_performance_metrics(player_stats):
    return create_plotly_charts(player_stats)

def plot_performance_distribution(player_stats, metric):
    if metric not in player_stats.columns:
        raise ValueError(f"Metric '{metric}' not found in dataframe")

    fig = go.Figure()

    fig.add_trace(go.Histogram(
        x=player_stats[metric],
        nbinsx=30,
        name=metric,
        marker=dict(color='purple', opacity=0.7)
    ))

    fig.update_layout(
        title=f'Distribution of {metric}',
        xaxis_title=metric,
        yaxis_title='Count',
        template='plotly_white'
    )

    return fig