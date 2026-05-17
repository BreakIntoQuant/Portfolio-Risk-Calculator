import matplotlib.pyplot as plt
import seaborn as sns


def plot_correlation_matrix(
    returns
):

    correlation_matrix = returns.corr()

    plt.figure(figsize=(10, 8))

    sns.heatmap(
        correlation_matrix,
        annot=True,
        cmap='coolwarm'
    )

    plt.title(
        'Portfolio Correlation Matrix'
    )

    plt.savefig(
        'charts/correlation_matrix.png'
    )

    print("Correlation matrix saved.")