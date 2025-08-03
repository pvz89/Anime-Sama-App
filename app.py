import streamlit as st

# Configure page settings
st.set_page_config(
    page_title="Anime Sama App - Best Anime Streaming Platform",
    page_icon="🎬",
    layout="centered"
)

# Custom CSS for styling
st.markdown("""
<style>
    .header {
        color: #6a0dad;
        text-align: center;
        font-size: 2.5rem;
        margin-bottom: 20px;
    }
    .feature-card {
        background-color: #f5f0ff;
        border-radius: 10px;
        padding: 20px;
        margin: 15px 0;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    .cta-button {
        display: block;
        width: 200px;
        margin: 30px auto;
        text-align: center;
        background-color: #7c4dff;
        color: white;
        padding: 12px;
        border-radius: 5px;
        font-weight: bold;
        text-decoration: none;
    }
    .footer {
        text-align: center;
        margin-top: 40px;
        color: #666;
    }
</style>
""", unsafe_allow_html=True)

# Header section
st.markdown('<h1 class="header">Anime Streaming Revolution</h1>', unsafe_allow_html=True)
st.image("https://via.placeholder.com/800x200?text=Anime+Sama+App+Banner", use_column_width=True)

# Primary backlink with anchor text
st.markdown(
    """
    <div style="text-align:center; margin:25px 0;">
        Discover thousands of HD anime at 
        <a href="https://animesama-app.com/" target="_blank" style="color:#6a0dad;font-weight:bold;font-size:1.2rem;">
            Anime Sama App
        </a>
    </div>
    """,
    unsafe_allow_html=True
)

# Features section
st.subheader("Why Choose Anime Sama App?")
st.markdown('<div class="feature-card">'
            '<h3>🎬 10,000+ Anime Titles</h3>'
            '<p>Largest collection including simulcasts and classics</p>'
            '</div>', unsafe_allow_html=True)

st.markdown('<div class="feature-card">'
            '<h3>🌟 Premium Streaming Quality</h3>'
            '<p>4K resolution with zero buffering guaranteed</p>'
            '</div>', unsafe_allow_html=True)

st.markdown('<div class="feature-card">'
            '<h3>📱 Multi-Platform Support</h3>'
            '<p>Watch on any device - iOS, Android, Smart TVs</p>'
            '</div>', unsafe_allow_html=True)

# Popular content
st.subheader("Trending on Anime Sama App")
col1, col2, col3 = st.columns(3)
with col1:
    st.image("https://via.placeholder.com/200x300?text=Jujutsu+Kaisen", caption="Jujutsu Kaisen", use_column_width=True)
with col2:
    st.image("https://via.placeholder.com/200x300?text=Attack+on+Titan", caption="Attack on Titan", use_column_width=True)
with col3:
    st.image("https://via.placeholder.com/200x300?text=One+Piece", caption="One Piece", use_column_width=True)

# Main call-to-action with anchor link
st.markdown(
    '<a href="https://animesama-app.com/" class="cta-button">Start Watching Free</a>',
    unsafe_allow_html=True
)

# Footer with secondary backlink
st.markdown(
    '<p class="footer">© 2023 Anime Sama App | '
    '<a href="https://animesama-app.com/" target="_blank">Official Anime Streaming Platform</a></p>',
    unsafe_allow_html=True
)
