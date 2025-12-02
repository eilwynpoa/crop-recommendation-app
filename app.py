import streamlit as st
import pandas as pd
import numpy as np
import streamlit.components.v1 as components

# Page configuration
st.set_page_config(page_title="Crop Recommendation System", page_icon="🌾", layout="wide")

# Title
st.title("🌾 Crop Recommendation System")
st.markdown("---")

# Crop database with optimal ranges
crop_database = [
    {"name": "Rice", "icon": "🌾", "n": [80, 100], "p": [40, 60], "k": [40, 60], "moisture": [80, 95], "ph": [5.5, 7.0]},
    {"name": "Wheat", "icon": "🌾", "n": [70, 90], "p": [40, 60], "k": [40, 60], "moisture": [40, 60], "ph": [6.0, 7.5]},
    {"name": "Corn", "icon": "🌽", "n": [80, 120], "p": [50, 80], "k": [60, 90], "moisture": [50, 70], "ph": [5.8, 7.0]},
    {"name": "Cotton", "icon": "🌱", "n": [60, 80], "p": [30, 50], "k": [40, 60], "moisture": [30, 50], "ph": [6.0, 7.5]},
    {"name": "Sugarcane", "icon": "🎋", "n": [90, 120], "p": [40, 60], "k": [80, 100], "moisture": [70, 90], "ph": [6.0, 7.5]},
    {"name": "Soybean", "icon": "🫘", "n": [20, 40], "p": [30, 50], "k": [30, 50], "moisture": [50, 70], "ph": [6.0, 7.0]},
    {"name": "Potato", "icon": "🥔", "n": [80, 100], "p": [50, 70], "k": [80, 100], "moisture": [60, 80], "ph": [5.0, 6.5]},
    {"name": "Tomato", "icon": "🍅", "n": [100, 140], "p": [60, 90], "k": [100, 140], "moisture": [60, 80], "ph": [6.0, 7.0]},
    {"name": "Barley", "icon": "🌾", "n": [50, 70], "p": [30, 50], "k": [30, 50], "moisture": [40, 60], "ph": [6.5, 7.5]},
    {"name": "Groundnut", "icon": "🥜", "n": [20, 40], "p": [40, 60], "k": [50, 70], "moisture": [50, 70], "ph": [6.0, 7.0]},
]

def calculate_score(crop, nitrogen, phosphorus, potassium, moisture, ph):
    """Calculate compatibility score for a crop based on input parameters"""
    
    # Calculate individual parameter scores
    n_score = 1.0 if crop["n"][0] <= nitrogen <= crop["n"][1] else \
              max(0, 1 - min(abs(nitrogen - crop["n"][0]), abs(nitrogen - crop["n"][1])) / 50)
    
    p_score = 1.0 if crop["p"][0] <= phosphorus <= crop["p"][1] else \
              max(0, 1 - min(abs(phosphorus - crop["p"][0]), abs(phosphorus - crop["p"][1])) / 50)
    
    k_score = 1.0 if crop["k"][0] <= potassium <= crop["k"][1] else \
              max(0, 1 - min(abs(potassium - crop["k"][0]), abs(potassium - crop["k"][1])) / 50)
    
    m_score = 1.0 if crop["moisture"][0] <= moisture <= crop["moisture"][1] else \
              max(0, 1 - min(abs(moisture - crop["moisture"][0]), abs(moisture - crop["moisture"][1])) / 50)
    
    ph_score = 1.0 if crop["ph"][0] <= ph <= crop["ph"][1] else \
               max(0, 1 - min(abs(ph - crop["ph"][0]), abs(ph - crop["ph"][1])) / 2)
    
    # Average score
    total_score = (n_score + p_score + k_score + m_score + ph_score) / 5
    return total_score

# Input section
st.header("Enter Soil Parameters")

col1, col2 = st.columns(2)

with col1:
    nitrogen = st.slider("Nitrogen (N) - kg/ha", 0, 200, 50, help="Amount of nitrogen in soil")
    phosphorus = st.slider("Phosphorus (P) - kg/ha", 0, 150, 50, help="Amount of phosphorus in soil")
    potassium = st.slider("Potassium (K) - kg/ha", 0, 150, 50, help="Amount of potassium in soil")

with col2:
    moisture = st.slider("Moisture - %", 0, 100, 50, help="Soil moisture percentage")
    ph = st.slider("pH Level", 3.0, 10.0, 7.0, 0.1, help="Soil pH level (acidity/alkalinity)")

st.markdown("---")

# Calculate recommendations
if st.button("🔍 Get Crop Recommendations", type="primary"):
    # Calculate scores for all crops
    results = []
    for crop in crop_database:
        score = calculate_score(crop, nitrogen, phosphorus, potassium, moisture, ph)
        results.append({
            "icon": crop["icon"],
            "name": crop["name"],
            "score": score,
            "n_range": f"{crop['n'][0]}-{crop['n'][1]}",
            "p_range": f"{crop['p'][0]}-{crop['p'][1]}",
            "k_range": f"{crop['k'][0]}-{crop['k'][1]}",
            "moisture_range": f"{crop['moisture'][0]}-{crop['moisture'][1]}%",
            "ph_range": f"{crop['ph'][0]}-{crop['ph'][1]}"
        })
    
    # Sort by score
    results.sort(key=lambda x: x["score"], reverse=True)
    
    # Display top 3 recommendations
    st.header("🏆 Top Crop Recommendations")
    
    medals = ["🥇", "🥈", "🥉"]
    
    for i, result in enumerate(results[:3]):
        match_percentage = result["score"] * 100
        
        # Color based on match percentage
        if match_percentage >= 80:
            color = "green"
        elif match_percentage >= 60:
            color = "orange"
        else:
            color = "red"
        
        with st.container():
            col1, col2, col3 = st.columns([1, 4, 2])
            
            with col1:
                st.markdown(f"## {medals[i]} {result['icon']}")
            
            with col2:
                st.markdown(f"### {result['name']}")
                st.markdown(f"**Optimal Ranges:**")
                st.markdown(f"N: {result['n_range']} | P: {result['p_range']} | K: {result['k_range']}")
                st.markdown(f"Moisture: {result['moisture_range']} | pH: {result['ph_range']}")
            
            with col3:
                st.markdown(f"## :{color}[{match_percentage:.0f}%]")
                st.markdown("**Match Score**")
            
            st.markdown("---")
    
    # Show all results in a table
    with st.expander("📊 View All Crop Scores"):
        df = pd.DataFrame([{
            "Rank": i+1,
            "Crop": f"{r['icon']} {r['name']}",
            "Match Score": f"{r['score']*100:.1f}%",
            "N Range": r['n_range'],
            "P Range": r['p_range'],
            "K Range": r['k_range'],
            "Moisture": r['moisture_range'],
            "pH": r['ph_range']
        } for i, r in enumerate(results)])
        
        st.dataframe(df, use_container_width=True, hide_index=True)

# Information section
with st.sidebar:
    st.header("ℹ️ About")
    st.markdown("""
    This app recommends crops based on your soil parameters:
    
    - **Nitrogen (N)**: Essential for plant growth and protein production
    - **Phosphorus (P)**: Important for root development and flowering
    - **Potassium (K)**: Helps with disease resistance and water regulation
    - **Moisture**: Soil water content percentage
    - **pH Level**: Soil acidity/alkalinity (7 is neutral)
    
    ### How to Use:
    1. Adjust the sliders to match your soil test results
    2. Click "Get Crop Recommendations"
    3. Review the top 3 recommended crops
    4. Check the optimal ranges to see how well your soil matches
    """)
    
    st.markdown("---")
    st.markdown("**Current Values:**")
    st.info(f"""
    N: {nitrogen} kg/ha
    P: {phosphorus} kg/ha
    K: {potassium} kg/ha
    Moisture: {moisture}%
    pH: {ph}
    """)

# PWA Injections (Add this at the very end)
st.markdown("""
<link rel="manifest" href="manifest.json">
<meta name="theme-color" content="#000000">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="CropRec">
""", unsafe_allow_html=True)

components.html("""
<script>
if ('serviceWorker' in navigator) {
  navigator.serviceWorker.register('/sw.js').then(function(reg) {
    console.log('Service Worker registered');
  }).catch(function(err) {
    console.log('Service Worker registration failed: ', err);
  });
}
</script>
""")