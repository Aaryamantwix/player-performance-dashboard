import seaborn as sns
import matplotlib.pyplot as plt


def create_seaborn_charts(data, metric='goals'):
    frame = data.copy()
    plt.figure(figsize=(10, 6))

    if metric in frame.columns:
        sns.histplot(frame[metric], bins=30, kde=True)
        plt.title(f'Distribution of {metric}')
        plt.xlabel(metric)
        plt.ylabel('Count')
    else:
        numeric_cols = frame.select_dtypes(include='number').columns.tolist()
        if not numeric_cols:
            plt.text(0.5, 0.5, 'No numeric columns available', ha='center', va='center')
            plt.axis('off')
            return plt.gcf()
        fallback = numeric_cols[0]
        sns.histplot(frame[fallback], bins=30, kde=True)
        plt.title(f'Distribution of {fallback}')
        plt.xlabel(fallback)
        plt.ylabel('Count')

    plt.tight_layout()
    return plt.gcf()

def plot_player_performance(data, player_name):
    player_data = data[data['player_name'] == player_name]
    if player_data.empty:
        print(f"No data found for player: {player_name}")
        return
    
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=player_data, x='season', y='performance_metric', marker='o')
    plt.title(f'Performance Over Seasons for {player_name}')
    plt.xlabel('Season')
    plt.ylabel('Performance Metric')
    plt.xticks(rotation=45)
    plt.grid()
    plt.tight_layout()
    plt.show()

def plot_performance_comparison(data, metric):
    plt.figure(figsize=(12, 8))
    sns.boxplot(data=data, x='playing_style', y=metric)
    plt.title(f'Performance Comparison by Playing Style for {metric}')
    plt.xlabel('Playing Style')
    plt.ylabel(metric)
    plt.xticks(rotation=45)
    plt.grid()
    plt.tight_layout()
    plt.show()


def plot_statistical_distributions(data, metric='goals'):
    fig = create_seaborn_charts(data, metric=metric)
    plt.show()
    return fig