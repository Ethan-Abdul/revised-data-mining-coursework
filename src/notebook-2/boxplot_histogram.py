def plot_boxplot_histogram(y, x, x_label, x_range, bins, colours):
    if y == 'DEATH_EVENT':
        classes = ['Surviving', 'Deceased']
        y_label = "Death Event"
    else:
        classes = ['Female', 'Male']
        y_label = "Gender"

    plt.figure(figsize=(12, 5)) # boxplot
    plt.boxplot(
        [df[df[y] == 1][x],
        df[df[y] == 0][x]],
        labels=[classes[1], classes[0]],
        widths=0.7, orientation='horizontal',
        patch_artist=True, boxprops=dict(facecolor=colours[0], color=colours[1]),
        medianprops=dict(color=colours[1], linewidth=2)
    )
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(f'Boxplot of {x_label}')
    plt.grid(alpha=0.5)
    plt.show()

    _, ax = plt.subplots(1, 2, figsize=(12, 4)) # histograms
    mean_val = np.mean(df[df[y] == 0][x])
    df[df[y] == 0][x].hist(
        bins=bins,
        edgecolor='black',
        alpha=0.7,
        grid=False,
        color=colours[0],
        ax=ax[0]
    )
    ax[0].axvline(
        mean_val, color='red', linestyle='dashed', linewidth=2, label=f'Mean: {mean_val:.2f}'
    )
    ax[0].set_xlabel(x_label)
    ax[0].set_ylabel('Frequency')
    ax[0].set_title(f'{x_label} Distribution for {classes[0]} Patients')
    ax[0].set_xticks(x_range)
    ax[0].legend()
    
    mean_val = np.mean(df[df[y] == 1][x])
    df[df[y] == 1][x].hist(
        bins=bins,
        edgecolor='black',
        alpha=0.7,
        grid=False,
        color=colours[0],
        ax=ax[1]
    )
    ax[1].axvline(
        mean_val, color='red', linestyle='dashed', linewidth=2, label=f'Mean: {mean_val:.2f}'
    )
    ax[1].set_xlabel(x_label)
    ax[1].set_ylabel('Frequency')
    ax[1].set_title(f'{x_label} Distribution for {classes[1]} Patients')
    ax[1].set_xticks(x_range)
    ax[1].legend()

    plt.show()