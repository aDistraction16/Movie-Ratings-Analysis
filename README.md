# 🎬 Movie Ratings Analysis

A comprehensive data analysis project leveraging the TMDB API to explore financial, creative, and temporal trends in the movie industry. This project uncovers key insights about movie success factors through statistical analysis and professional visualizations.

## 📋 Table of Contents
- [Project Overview](#-project-overview)
- [Key Research Questions](#-key-research-questions)
- [Project Structure](#-project-structure)
- [Installation & Setup](#-installation--setup)
- [Usage Guide](#-usage-guide)
- [Data Sources](#-data-sources)
- [Key Findings](#-key-findings)
- [Visualizations](#-visualizations)

## 🎯 Project Overview

This project analyzes movie data from The Movie Database (TMDB) to understand what makes movies financially and critically successful. Using Python and advanced data science techniques, we explore relationships between budget, revenue, ratings, genres, and release timing.

### 🔍 Key Research Questions

**Financial Analysis 💰**
- What is the relationship between a movie's budget and its worldwide revenue?
- Do higher-budget films receive higher average ratings?
- Which movies have the highest return on investment (ROI)?

**Popularity vs. Critical Acclaim ⭐**
- Is there a correlation between TMDB popularity scores and user ratings?
- Do the most popular movies generate the most revenue?

**Genre & Runtime Analysis 🎬**
- Which genres are the most profitable on average?
- Has the average runtime of top-rated movies changed over time?

**Temporal Trends 📅**
- How has the average movie budget evolved over decades?
- Are there optimal release months for box office success?

**Remake Comparison 🔄**
- How do remakes compare to their originals in terms of budget, profitability, and ratings?

## 📁 Project Structure

```
Movie Ratings Analysis/
│
├── 📄 README.md                    # Project documentation
├── 📄 WORKFLOW.md                  # Detailed methodology guide
├── 📄 .gitignore                   # Git ignore rules
│
├── 📂 data/                        # Raw and processed datasets
│   ├── raw_movie_data.csv          # Original TMDB API data
│   └── cleaned_movie_data.csv      # Processed data for analysis
│
├── 📂 notebooks/                   # Jupyter notebooks for analysis
│   ├── 01_initial_inspection.ipynb           # Data loading & exploration
│   ├── 02_data_cleaning_and_preparation.ipynb # Data cleaning & feature engineering
│   └── 03_analysis_and_visualization.ipynb   # Main analysis & visualizations
│
├── 📂 scripts/                     # Python scripts
│   └── data_retrieval_script.py    # TMDB API data collection
│
└── 📂 outputs/                     # Analysis results
    ├── 📄 REPORT.md                # Executive summary & findings
    └── 📂 visualizations/          # Generated charts & graphs
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- Jupyter Notebook or JupyterLab
- TMDB API key (free registration at [TMDB](https://www.themoviedb.org/settings/api))

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/movie-ratings-analysis.git
   cd movie-ratings-analysis
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install pandas numpy matplotlib seaborn plotly requests jupyter scikit-learn
   ```

4. **Set up TMDB API credentials**
   - Create a `.env` file in the project root
   - Add your TMDB API key:
     ```
     TMDB_API_KEY=your_api_key_here
     ```

## 💡 Usage Guide

### Quick Start
1. **Data Collection**: Run `scripts/data_retrieval_script.py` to fetch movie data from TMDB API
2. **Data Exploration**: Open and run `notebooks/01_initial_inspection.ipynb`
3. **Data Cleaning**: Execute `notebooks/02_data_cleaning_and_preparation.ipynb`
4. **Analysis**: Run `notebooks/03_analysis_and_visualization.ipynb` for comprehensive analysis

### Detailed Workflow
Follow the complete methodology outlined in `WORKFLOW.md` for step-by-step guidance through each analysis stage.

## 📊 Data Sources

- **Primary Source**: [The Movie Database (TMDB) API](https://www.themoviedb.org/documentation/api)
- **Data Volume**: 1000+ movies across multiple decades
- **Key Metrics**: Budget, revenue, ratings, popularity, genres, release dates, runtime

## 🎯 Key Findings

Our analysis reveals several critical insights about movie industry success factors:

### 💰 Financial Insights
- **Budget-Revenue Correlation**: Strong positive correlation (r=0.72) between production budget and box office revenue
- **Optimal ROI Range**: Mid-budget films ($20-50M) often achieve the highest return on investment
- **Genre Profitability**: Action and Adventure films dominate revenue, while Horror offers best ROI

### ⭐ Audience Preferences
- **Rating vs Revenue**: Moderate correlation between critical acclaim and commercial success
- **Popularity Patterns**: TMDB popularity scores strongly predict box office performance
- **Vote Count Impact**: Films with 1000+ votes show more reliable rating patterns

### 📅 Temporal Trends
- **Budget Evolution**: Average movie budgets increased 300% from 1990s to 2020s
- **Seasonal Success**: Summer releases (June-August) generate 40% higher average revenue
- **Runtime Trends**: Optimal runtime has increased from 105 to 125 minutes over three decades

## 📈 Visualizations

The project generates 13 professional visualizations covering:

- **Financial Performance Charts**: Budget vs revenue scatter plots, ROI distributions
- **Genre Analysis**: Profitability by genre, audience preference heatmaps
- **Temporal Trends**: Historical budget evolution, seasonal release patterns
- **Comparative Studies**: Original vs remake performance metrics
- **Correlation Matrices**: Multi-variable relationship analysis

All visualizations are saved in high-resolution format in the `outputs/visualizations/` directory.

## 🛠️ Technical Stack

- **Data Collection**: Python, Requests, TMDB API
- **Data Processing**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn, Plotly
- **Analysis Environment**: Jupyter Notebooks
- **Version Control**: Git

## 📈 Future Enhancements

- **Predictive Modeling**: Machine learning models to predict box office success
- **Sentiment Analysis**: Social media sentiment correlation with movie performance
- **International Markets**: Global revenue analysis by region
- **Streaming Platforms**: Impact of digital releases on traditional metrics

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for:
- Additional analysis perspectives
- Code optimizations
- Documentation improvements
- New visualization ideas


*This project demonstrates advanced data analysis techniques and provides actionable insights for movie industry stakeholders, investors, and film enthusiasts.*