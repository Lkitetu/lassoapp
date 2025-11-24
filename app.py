"""
Lasso Path Explorer - Interactive Lasso Regression Visualization Tool
A professional Streamlit app for understanding and visualizing Lasso Regression
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from sklearn.linear_model import Lasso, LassoCV, Ridge, LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
from sklearn.datasets import fetch_california_housing, load_diabetes
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Lasso Path Explorer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .info-box {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Title and description
st.markdown('<h1 class="main-header">📊 Lasso Path Explorer</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Interactive visualization tool for understanding Lasso Regression and regularization paths</p>', unsafe_allow_html=True)

# Sidebar for main controls
with st.sidebar:
    st.header("⚙️ Controls")
    
    # Dataset selection
    st.subheader("📁 Data Source")
    data_source = st.radio(
        "Choose data source:",
        ["Sample Dataset", "Upload CSV"],
        help="Select a built-in sample dataset or upload your own CSV file"
    )
    
    # Alpha range controls
    st.subheader("🎚️ Alpha Range")
    alpha_min = st.slider(
        "Min Log(α):",
        min_value=-4.0,
        max_value=2.0,
        value=-2.0,
        step=0.1,
        help="Minimum value for log(alpha) in regularization path"
    )
    alpha_max = st.slider(
        "Max Log(α):",
        min_value=-4.0,
        max_value=2.0,
        value=1.0,
        step=0.1,
        help="Maximum value for log(alpha) in regularization path"
    )
    
    # Number of alphas for path
    n_alphas = st.slider(
        "Number of α values:",
        min_value=50,
        max_value=200,
        value=100,
        step=10,
        help="Number of alpha values to compute in the regularization path"
    )
    
    # CV folds
    cv_folds = st.slider(
        "CV Folds:",
        min_value=3,
        max_value=10,
        value=5,
        step=1,
        help="Number of folds for cross-validation"
    )
    
    # Test size
    test_size = st.slider(
        "Test Size:",
        min_value=0.1,
        max_value=0.4,
        value=0.2,
        step=0.05,
        help="Proportion of data to use for testing"
    )


@st.cache_data
def load_sample_datasets():
    """Load sample datasets"""
    datasets = {}
    
    # California Housing
    try:
        cal_housing = fetch_california_housing()
        df_cal = pd.DataFrame(cal_housing.data, columns=cal_housing.feature_names)
        df_cal['MedHouseVal'] = cal_housing.target
        datasets['California Housing'] = {
            'data': df_cal,
            'target': 'MedHouseVal',
            'description': 'California housing prices dataset with 8 features'
        }
    except:
        pass
    
    # Diabetes
    try:
        diabetes = load_diabetes()
        df_diab = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)
        df_diab['target'] = diabetes.target
        datasets['Diabetes'] = {
            'data': df_diab,
            'target': 'target',
            'description': 'Diabetes progression dataset with 10 features'
        }
    except:
        pass
    
    return datasets


def load_data():
    """Load data based on user selection"""
    if data_source == "Sample Dataset":
        datasets = load_sample_datasets()
        if not datasets:
            st.error("No sample datasets available. Please upload a CSV file.")
            return None, None, None
        
        dataset_name = st.selectbox(
            "Select sample dataset:",
            list(datasets.keys()),
            help="Choose from available sample datasets"
        )
        
        df = datasets[dataset_name]['data'].copy()
        default_target = datasets[dataset_name]['target']
        description = datasets[dataset_name]['description']
        
        st.info(f"📋 {description}")
        return df, default_target, None
    
    else:  # Upload CSV
        uploaded_file = st.file_uploader(
            "Upload CSV file",
            type=['csv'],
            help="Upload your own CSV file for analysis"
        )
        
        if uploaded_file is not None:
            try:
                df = pd.read_csv(uploaded_file)
                return df, None, None
            except Exception as e:
                st.error(f"Error reading file: {str(e)}")
                return None, None, None
        else:
            return None, None, None


# Main content area
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Data", 
    "📈 Lasso Path", 
    "🎯 CV Optimizer", 
    "🔮 Predictions", 
    "📋 Model Comparison"
])

# ============================================================================
# TAB 1: DATA SECTION
# ============================================================================
with tab1:
    st.header("📊 Data Overview")
    
    with st.expander("ℹ️ About Lasso Regression", expanded=False):
        st.markdown("""
        **Lasso (Least Absolute Shrinkage and Selection Operator)** is a regularization technique for linear regression.
        
        - **Key Feature**: L1 regularization that can drive coefficients to exactly zero, performing automatic feature selection
        - **Regularization Parameter (α)**: Controls the strength of regularization
          - Higher α → More coefficients become zero (stronger regularization)
          - Lower α → More coefficients remain non-zero (weaker regularization)
        - **Use Cases**: When you have many features and suspect many are irrelevant
        - **Advantage**: Produces sparse models (fewer features) that are easier to interpret
        """)
    
    df, default_target, _ = load_data()
    
    if df is not None:
        # Data preview
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("Data Preview")
            st.dataframe(df.head(10), use_container_width=True)
        
        with col2:
            st.subheader("Data Info")
            st.metric("Rows", len(df))
            st.metric("Columns", len(df.columns))
            st.metric("Missing Values", df.isnull().sum().sum())
        
        # Handle missing values
        if df.isnull().sum().sum() > 0:
            st.warning("⚠️ Dataset contains missing values. They will be dropped.")
            df = df.dropna()
        
        # Select target and features
        st.subheader("Select Target and Features")
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        if len(numeric_cols) < 2:
            st.error("Dataset must have at least 2 numeric columns (one for target, one for features)")
        else:
            col1, col2 = st.columns(2)
            
            with col1:
                target_col = st.selectbox(
                    "Select Target Variable:",
                    numeric_cols,
                    index=0 if default_target is None else numeric_cols.index(default_target) if default_target in numeric_cols else 0,
                    help="The variable you want to predict"
                )
            
            with col2:
                feature_cols = st.multiselect(
                    "Select Features:",
                    [col for col in numeric_cols if col != target_col],
                    default=[col for col in numeric_cols if col != target_col][:min(10, len(numeric_cols)-1)],
                    help="Select features to use in the model (hold Ctrl/Cmd to select multiple)"
                )
            
            if len(feature_cols) > 0:
                # Prepare data
                X = df[feature_cols].values
                y = df[target_col].values
                
                # Store in session state
                st.session_state['X'] = X
                st.session_state['y'] = y
                st.session_state['feature_names'] = feature_cols
                st.session_state['target_name'] = target_col
                st.session_state['df'] = df
                
                # Show statistics
                st.subheader("Data Statistics")
                stats_df = pd.DataFrame({
                    'Feature': feature_cols,
                    'Mean': [df[col].mean() for col in feature_cols],
                    'Std': [df[col].std() for col in feature_cols],
                    'Min': [df[col].min() for col in feature_cols],
                    'Max': [df[col].max() for col in feature_cols]
                })
                st.dataframe(stats_df, use_container_width=True)
                
                st.success(f"✅ Data loaded successfully! {len(feature_cols)} features selected.")
            else:
                st.warning("Please select at least one feature.")
    else:
        st.info("👆 Please select a data source and load your data above.")

# ============================================================================
# TAB 2: LASSO PATH VISUALIZATION
# ============================================================================
with tab2:
    st.header("📈 Lasso Regularization Path")
    
    with st.expander("ℹ️ Understanding the Regularization Path", expanded=False):
        st.markdown("""
        The **regularization path** shows how each coefficient changes as the regularization parameter α increases.
        
        - **X-axis**: Log(α) - the regularization strength (higher = more regularization)
        - **Y-axis**: Coefficient values
        - **Lines**: Each colored line represents one feature's coefficient
        - **Interpretation**: 
          - As α increases, coefficients shrink toward zero
          - When a line hits zero, that feature is eliminated from the model
          - The path helps you understand feature importance and model sparsity
        """)
    
    if 'X' in st.session_state and 'y' in st.session_state:
        X = st.session_state['X']
        y = st.session_state['y']
        feature_names = st.session_state['feature_names']
        
        # Scale features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        y_scaled = (y - y.mean()) / y.std()
        
        # Generate alpha values
        alphas = np.logspace(alpha_min, alpha_max, n_alphas)
        
        # Compute regularization path
        @st.cache_data
        def compute_lasso_path(X_scaled, y_scaled, alphas):
            """Compute Lasso path for all alphas"""
            coefs = []
            for alpha in alphas:
                lasso = Lasso(alpha=alpha, max_iter=2000)
                lasso.fit(X_scaled, y_scaled)
                coefs.append(lasso.coef_)
            return np.array(coefs)
        
        coefs = compute_lasso_path(X_scaled, y_scaled, alphas)
        
        # Create interactive plot
        fig = go.Figure()
        
        # Add lines for each feature
        colors = px.colors.qualitative.Set3
        for i, feature in enumerate(feature_names):
            fig.add_trace(go.Scatter(
                x=np.log10(alphas),
                y=coefs[:, i],
                mode='lines',
                name=feature,
                line=dict(color=colors[i % len(colors)], width=2),
                hovertemplate=f'<b>{feature}</b><br>Log(α): %{{x:.2f}}<br>Coefficient: %{{y:.4f}}<extra></extra>'
            ))
        
        # Add zero line
        fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)
        
        # Interactive alpha slider
        st.subheader("🎚️ Interactive Alpha Control")
        current_alpha_log = st.slider(
            "Select Log(α):",
            min_value=float(alpha_min),
            max_value=float(alpha_max),
            value=float((alpha_min + alpha_max) / 2),
            step=0.01,
            help="Adjust this slider to see how coefficients change at different alpha values"
        )
        
        current_alpha = 10 ** current_alpha_log
        current_idx = np.argmin(np.abs(np.log10(alphas) - current_alpha_log))
        current_coefs = coefs[current_idx, :]
        
        # Add vertical line for current alpha
        fig.add_vline(
            x=current_alpha_log,
            line_dash="dot",
            line_color="red",
            line_width=2,
            annotation_text=f"Current α = {current_alpha:.4f}"
        )
        
        # Update layout
        fig.update_layout(
            title="Lasso Regularization Path",
            xaxis_title="Log(α)",
            yaxis_title="Coefficient Value",
            hovermode='closest',
            height=600,
            template="plotly_white",
            legend=dict(orientation="v", yanchor="top", y=1, xanchor="left", x=1.02)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Show current coefficients
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader(f"Coefficients at α = {current_alpha:.4f}")
            coef_df = pd.DataFrame({
                'Feature': feature_names,
                'Coefficient': current_coefs,
                'Status': ['Eliminated' if abs(c) < 1e-6 else 'Active' for c in current_coefs]
            }).sort_values('Coefficient', key=abs, ascending=False)
            
            st.dataframe(coef_df, use_container_width=True)
        
        with col2:
            st.subheader("Model Summary")
            n_active = np.sum(np.abs(current_coefs) > 1e-6)
            n_eliminated = len(feature_names) - n_active
            
            st.metric("Active Features", n_active)
            st.metric("Eliminated Features", n_eliminated)
            st.metric("Sparsity", f"{(n_eliminated/len(feature_names)*100):.1f}%")
        
        # Key insights
        with st.expander("💡 Key Insights", expanded=True):
            eliminated_features = [f for f, c in zip(feature_names, current_coefs) if abs(c) < 1e-6]
            active_features = [f for f, c in zip(feature_names, current_coefs) if abs(c) >= 1e-6]
            
            if eliminated_features:
                st.write(f"**Eliminated Features ({len(eliminated_features)}):** {', '.join(eliminated_features[:5])}")
                if len(eliminated_features) > 5:
                    st.write(f"... and {len(eliminated_features) - 5} more")
            
            if active_features:
                top_features = sorted(zip(active_features, current_coefs[[i for i, f in enumerate(feature_names) if f in active_features]]), 
                                    key=lambda x: abs(x[1]), reverse=True)[:3]
                st.write(f"**Top Features by Magnitude:**")
                for feat, coef in top_features:
                    st.write(f"  - {feat}: {coef:.4f}")
    else:
        st.info("👆 Please load and prepare your data in the 'Data' tab first.")

# ============================================================================
# TAB 3: CROSS-VALIDATION OPTIMIZER
# ============================================================================
with tab3:
    st.header("🎯 Cross-Validation Optimizer")
    
    with st.expander("ℹ️ About Cross-Validation", expanded=False):
        st.markdown("""
        **Cross-Validation (CV)** helps find the optimal regularization parameter α.
        
        - **Process**: The data is split into k folds, and the model is trained k times
        - **CV Score**: Average performance across all folds (lower MSE or higher R² is better)
        - **Optimal α**: The alpha value that gives the best CV score
        - **Why it matters**: Prevents overfitting by testing on unseen data
        """)
    
    if 'X' in st.session_state and 'y' in st.session_state:
        X = st.session_state['X']
        y = st.session_state['y']
        feature_names = st.session_state['feature_names']
        
        # Scale features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        y_scaled = (y - y.mean()) / y.std()
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y_scaled, test_size=test_size, random_state=42
        )
        
        # Run LassoCV
        with st.spinner("Running cross-validation... This may take a moment."):
            alphas_cv = np.logspace(alpha_min, alpha_max, n_alphas)
            lasso_cv = LassoCV(alphas=alphas_cv, cv=cv_folds, max_iter=2000, random_state=42)
            lasso_cv.fit(X_train, y_train)
        
        optimal_alpha = lasso_cv.alpha_
        optimal_alpha_log = np.log10(optimal_alpha)
        
        # Get CV scores
        cv_scores = -lasso_cv.mse_path_  # Negative because LassoCV uses negative MSE
        cv_mean = np.mean(cv_scores, axis=1)
        cv_std = np.std(cv_scores, axis=1)
        
        # Create CV plot
        fig = go.Figure()
        
        # Mean CV score
        fig.add_trace(go.Scatter(
            x=np.log10(lasso_cv.alphas_),
            y=cv_mean,
            mode='lines',
            name='Mean CV Score',
            line=dict(color='blue', width=2),
            error_y=dict(type='data', array=cv_std, visible=True),
            hovertemplate='Log(α): %{x:.2f}<br>CV Score: %{y:.4f}<extra></extra>'
        ))
        
        # Optimal alpha marker
        optimal_idx = np.argmin(np.abs(lasso_cv.alphas_ - optimal_alpha))
        fig.add_trace(go.Scatter(
            x=[optimal_alpha_log],
            y=[cv_mean[optimal_idx]],
            mode='markers',
            name=f'Optimal α = {optimal_alpha:.4f}',
            marker=dict(size=15, color='red', symbol='star'),
            hovertemplate=f'Optimal α = {optimal_alpha:.4f}<br>CV Score: {cv_mean[optimal_idx]:.4f}<extra></extra>'
        ))
        
        fig.update_layout(
            title="Cross-Validation Score vs Alpha",
            xaxis_title="Log(α)",
            yaxis_title="CV Score (Negative MSE)",
            hovermode='closest',
            height=500,
            template="plotly_white"
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Train model with optimal alpha
        lasso_optimal = Lasso(alpha=optimal_alpha, max_iter=2000)
        lasso_optimal.fit(X_train, y_train)
        
        # Predictions
        y_train_pred = lasso_optimal.predict(X_train)
        y_test_pred = lasso_optimal.predict(X_test)
        
        # Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Optimal α", f"{optimal_alpha:.4f}")
        
        with col2:
            train_r2 = r2_score(y_train, y_train_pred)
            st.metric("Train R²", f"{train_r2:.4f}")
        
        with col3:
            test_r2 = r2_score(y_test, y_test_pred)
            st.metric("Test R²", f"{test_r2:.4f}")
        
        with col4:
            n_nonzero = np.sum(np.abs(lasso_optimal.coef_) > 1e-6)
            st.metric("Active Features", n_nonzero)
        
        # Detailed metrics
        st.subheader("Performance Metrics")
        metrics_df = pd.DataFrame({
            'Metric': ['R²', 'RMSE', 'MAE'],
            'Train': [
                r2_score(y_train, y_train_pred),
                np.sqrt(mean_squared_error(y_train, y_train_pred)),
                mean_absolute_error(y_train, y_train_pred)
            ],
            'Test': [
                r2_score(y_test, y_test_pred),
                np.sqrt(mean_squared_error(y_test, y_test_pred)),
                mean_absolute_error(y_test, y_test_pred)
            ]
        })
        st.dataframe(metrics_df, use_container_width=True)
        
        # Store optimal model
        st.session_state['optimal_lasso'] = lasso_optimal
        st.session_state['optimal_alpha'] = optimal_alpha
        st.session_state['scaler'] = scaler
        st.session_state['y_mean'] = y.mean()
        st.session_state['y_std'] = y.std()
        
        # Key insights
        with st.expander("💡 Key Insights", expanded=True):
            eliminated = [f for f, c in zip(feature_names, lasso_optimal.coef_) if abs(c) < 1e-6]
            active = [f for f, c in zip(feature_names, lasso_optimal.coef_) if abs(c) >= 1e-6]
            
            st.write(f"**Model selected {len(active)} out of {len(feature_names)} features**")
            st.write(f"**Sparsity: {len(eliminated)/len(feature_names)*100:.1f}% of features eliminated**")
            
            if len(active) > 0:
                top_features = sorted(zip(active, lasso_optimal.coef_[[i for i, f in enumerate(feature_names) if f in active]]),
                                    key=lambda x: abs(x[1]), reverse=True)[:5]
                st.write("**Most Important Features:**")
                for feat, coef in top_features:
                    st.write(f"  - {feat}: {coef:.4f}")
    else:
        st.info("👆 Please load and prepare your data in the 'Data' tab first.")

# ============================================================================
# TAB 4: PREDICTION INTERFACE
# ============================================================================
with tab4:
    st.header("🔮 Prediction Interface")
    
    with st.expander("ℹ️ About Predictions", expanded=False):
        st.markdown("""
        Use the optimal Lasso model to make predictions on new data.
        
        - Adjust the feature values using the sliders below
        - The prediction updates in real-time
        - Values are automatically scaled to match the training data
        """)
    
    if 'optimal_lasso' in st.session_state:
        lasso_model = st.session_state['optimal_lasso']
        scaler = st.session_state['scaler']
        feature_names = st.session_state['feature_names']
        y_mean = st.session_state['y_mean']
        y_std = st.session_state['y_std']
        df = st.session_state['df']
        target_name = st.session_state['target_name']
        
        st.subheader("Input Feature Values")
        
        # Create input sliders for each feature
        feature_values = {}
        cols = st.columns(3)
        
        for i, feature in enumerate(feature_names):
            col_idx = i % 3
            with cols[col_idx]:
                min_val = float(df[feature].min())
                max_val = float(df[feature].max())
                mean_val = float(df[feature].mean())
                
                feature_values[feature] = st.slider(
                    feature,
                    min_value=min_val,
                    max_value=max_val,
                    value=mean_val,
                    step=(max_val - min_val) / 100,
                    help=f"Range: [{min_val:.2f}, {max_val:.2f}]"
                )
        
        # Prepare input for prediction
        input_array = np.array([[feature_values[f] for f in feature_names]])
        input_scaled = scaler.transform(input_array)
        
        # Make prediction
        pred_scaled = lasso_model.predict(input_scaled)[0]
        pred_original = pred_scaled * y_std + y_mean
        
        # Display prediction
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("### 🎯 Prediction")
            st.markdown(f"""
            <div class="metric-card">
                <h2 style="color: #1f77b4; margin: 0;">{pred_original:.4f}</h2>
                <p style="color: #666; margin: 0;">{target_name}</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Show feature contributions
        st.subheader("Feature Contributions")
        contributions = lasso_model.coef_ * input_scaled[0]
        contrib_df = pd.DataFrame({
            'Feature': feature_names,
            'Coefficient': lasso_model.coef_,
            'Scaled Input': input_scaled[0],
            'Contribution': contributions
        }).sort_values('Contribution', key=abs, ascending=False)
        
        st.dataframe(contrib_df, use_container_width=True)
        
        # Visualization of contributions
        fig = go.Figure()
        colors_bar = ['#1f77b4' if c > 0 else '#ff7f0e' for c in contributions]
        fig.add_trace(go.Bar(
            x=feature_names,
            y=contributions,
            marker_color=colors_bar,
            text=[f'{c:.3f}' for c in contributions],
            textposition='outside',
            hovertemplate='<b>%{x}</b><br>Contribution: %{y:.4f}<extra></extra>'
        ))
        fig.update_layout(
            title="Feature Contributions to Prediction",
            xaxis_title="Feature",
            yaxis_title="Contribution",
            height=400,
            template="plotly_white",
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig, use_container_width=True)
        
    else:
        st.info("👆 Please run the Cross-Validation Optimizer first to train the optimal model.")

# ============================================================================
# TAB 5: MODEL COMPARISON
# ============================================================================
with tab5:
    st.header("📋 Model Comparison")
    
    with st.expander("ℹ️ About Model Comparison", expanded=False):
        st.markdown("""
        Compare different regularization approaches:
        
        - **Lasso (L1)**: Can eliminate features (coefficients = 0), produces sparse models
        - **Ridge (L2)**: Shrinks coefficients but rarely eliminates them, all features remain
        - **OLS (Ordinary Least Squares)**: No regularization, uses all features
        
        **When to use Lasso**: When you suspect many features are irrelevant and want feature selection.
        """)
    
    if 'X' in st.session_state and 'y' in st.session_state:
        X = st.session_state['X']
        y = st.session_state['y']
        feature_names = st.session_state['feature_names']
        
        # Scale features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        y_scaled = (y - y.mean()) / y.std()
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y_scaled, test_size=test_size, random_state=42
        )
        
        # Train models
        with st.spinner("Training models for comparison..."):
            # Lasso (use optimal alpha if available, otherwise use default)
            if 'optimal_alpha' in st.session_state:
                alpha_lasso = st.session_state['optimal_alpha']
            else:
                alpha_lasso = 0.1
            
            lasso = Lasso(alpha=alpha_lasso, max_iter=2000)
            lasso.fit(X_train, y_train)
            
            # Ridge (use similar alpha)
            ridge = Ridge(alpha=alpha_lasso, max_iter=2000)
            ridge.fit(X_train, y_train)
            
            # OLS
            ols = LinearRegression()
            ols.fit(X_train, y_train)
        
        # Get predictions
        models = {
            'Lasso': lasso,
            'Ridge': ridge,
            'OLS': ols
        }
        
        results = []
        for name, model in models.items():
            y_train_pred = model.predict(X_train)
            y_test_pred = model.predict(X_test)
            
            n_nonzero = np.sum(np.abs(model.coef_) > 1e-6) if hasattr(model, 'coef_') else len(model.coef_)
            
            results.append({
                'Model': name,
                'Train R²': r2_score(y_train, y_train_pred),
                'Test R²': r2_score(y_test, y_test_pred),
                'Train RMSE': np.sqrt(mean_squared_error(y_train, y_train_pred)),
                'Test RMSE': np.sqrt(mean_squared_error(y_test, y_test_pred)),
                'Train MAE': mean_absolute_error(y_train, y_train_pred),
                'Test MAE': mean_absolute_error(y_test, y_test_pred),
                'Non-zero Coefs': n_nonzero,
                'Sparsity %': f"{(1 - n_nonzero/len(feature_names))*100:.1f}%" if name == 'Lasso' else "0.0%"
            })
        
        results_df = pd.DataFrame(results)
        st.dataframe(results_df, use_container_width=True)
        
        # Visual comparison
        st.subheader("Visual Comparison")
        
        metrics_to_plot = ['Train R²', 'Test R²', 'Train RMSE', 'Test RMSE']
        fig = go.Figure()
        
        for metric in metrics_to_plot:
            fig.add_trace(go.Bar(
                name=metric,
                x=results_df['Model'],
                y=results_df[metric],
                hovertemplate=f'{metric}: %{{y:.4f}}<extra></extra>'
            ))
        
        fig.update_layout(
            title="Model Performance Comparison",
            xaxis_title="Model",
            yaxis_title="Metric Value",
            barmode='group',
            height=500,
            template="plotly_white"
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Coefficient comparison
        st.subheader("Coefficient Comparison")
        
        coef_comparison = pd.DataFrame({
            'Feature': feature_names,
            'Lasso': lasso.coef_,
            'Ridge': ridge.coef_,
            'OLS': ols.coef_
        })
        
        st.dataframe(coef_comparison, use_container_width=True)
        
        # Coefficient visualization
        fig = go.Figure()
        
        for model_name, coefs in [('Lasso', lasso.coef_), ('Ridge', ridge.coef_), ('OLS', ols.coef_)]:
            fig.add_trace(go.Bar(
                name=model_name,
                x=feature_names,
                y=coefs,
                hovertemplate=f'<b>%{{x}}</b><br>{model_name}: %{{y:.4f}}<extra></extra>'
            ))
        
        fig.update_layout(
            title="Coefficient Comparison Across Models",
            xaxis_title="Feature",
            yaxis_title="Coefficient Value",
            barmode='group',
            height=500,
            template="plotly_white",
            xaxis_tickangle=-45
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Key insights
        with st.expander("💡 Key Insights", expanded=True):
            lasso_sparsity = (1 - np.sum(np.abs(lasso.coef_) > 1e-6) / len(feature_names)) * 100
            ridge_sparsity = (1 - np.sum(np.abs(ridge.coef_) > 1e-6) / len(feature_names)) * 100
            
            st.write(f"**Lasso eliminated {lasso_sparsity:.1f}% of features**, making it more interpretable.")
            st.write(f"**Ridge kept all features** but shrunk their coefficients.")
            st.write(f"**OLS used all features** with no regularization.")
            
            if results_df.loc[results_df['Model'] == 'Lasso', 'Test R²'].values[0] >= results_df.loc[results_df['Model'] == 'OLS', 'Test R²'].values[0] * 0.95:
                st.success("✅ Lasso achieved similar performance to OLS with fewer features!")
            else:
                st.info("ℹ️ Lasso traded some performance for model simplicity and interpretability.")
    else:
        st.info("👆 Please load and prepare your data in the 'Data' tab first.")

# ============================================================================
# FOOTER / ABOUT SECTION
# ============================================================================
st.markdown("---")
with st.expander("ℹ️ About Lasso Path Explorer", expanded=False):
    st.markdown("""
    **Lasso Path Explorer** is an interactive tool for understanding Lasso Regression and regularization.
    
    ### Features:
    - 📊 **Data Management**: Upload your own data or use sample datasets
    - 📈 **Regularization Path**: Visualize how coefficients change with α
    - 🎯 **CV Optimization**: Find the optimal regularization parameter
    - 🔮 **Predictions**: Make predictions with real-time updates
    - 📋 **Model Comparison**: Compare Lasso, Ridge, and OLS side-by-side
    
    ### Built with:
    - Streamlit for the interactive interface
    - scikit-learn for machine learning models
    - Plotly for interactive visualizations
    - Pandas and NumPy for data manipulation
    
    ### Educational Value:
    This tool helps you understand:
    - How L1 regularization works
    - The concept of regularization paths
    - Feature selection through sparsity
    - Cross-validation for hyperparameter tuning
    - Model comparison and trade-offs
    
    **Perfect for learning, teaching, or portfolio demonstration!**
    """)

