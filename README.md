# 📊 Lasso Path Explorer

A professional, interactive Streamlit application for understanding and visualizing Lasso Regression and regularization paths.

## Features

- 📊 **Data Management**: Upload your own CSV files or use built-in sample datasets (California Housing, Diabetes)
- 📈 **Interactive Regularization Path**: Visualize how coefficients change as alpha (regularization parameter) increases
- 🎯 **Cross-Validation Optimizer**: Automatically find the optimal alpha using LassoCV
- 🔮 **Real-time Predictions**: Make predictions with interactive feature sliders
- 📋 **Model Comparison**: Compare Lasso, Ridge, and OLS side-by-side

## Installation

```bash
pip install -r requirements.txt
```

## Running Locally

```bash
streamlit run app.py
```

The app will be available at `http://localhost:8501`

## Deployment to Streamlit Cloud

1. **Push to GitHub**: 
   - Create a new repository on GitHub
   - Push this entire folder to the repository

2. **Deploy on Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account
   - Click "New app"
   - Select your repository
   - Set the main file path to: `app.py`
   - Click "Deploy"

3. **Your app will be live!** 🚀

## Requirements

- Python 3.8+
- See `requirements.txt` for package dependencies

## Usage

1. **Load Data**: Choose a sample dataset or upload your own CSV file
2. **Select Features**: Choose your target variable and features
3. **Explore Lasso Path**: See how coefficients change with regularization
4. **Find Optimal Alpha**: Use cross-validation to find the best model
5. **Make Predictions**: Use the interactive prediction interface
6. **Compare Models**: See how Lasso compares to Ridge and OLS

## Educational Value

This tool helps you understand:
- How L1 regularization works
- The concept of regularization paths
- Feature selection through sparsity
- Cross-validation for hyperparameter tuning
- Model comparison and trade-offs

Perfect for learning, teaching, or portfolio demonstration!

## License

This project is open source and available for educational and portfolio purposes.

