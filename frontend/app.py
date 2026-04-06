import os
import requests
import streamlit as st

st.set_page_config(page_title="ToxiGuard", layout="centered")

DEFAULT_API_URL = "http://localhost:8000"
API_BASE_URL = os.getenv("API_BASE_URL", DEFAULT_API_URL).rstrip("/")

st.title("🛡️ ToxiGuard")
st.subheader("Real-Time Toxic Comment Detection")
st.markdown(
    "Enter a comment below and classify it as **toxic** or **non-toxic** using the deployed ML API."
)

with st.sidebar:
    st.header("API Configuration")
    api_url_input = st.text_input("Backend API URL", value=API_BASE_URL)
    API_BASE_URL = api_url_input.rstrip("/")
    st.caption("Example: http://localhost:8000 or your Render backend URL")

comment = st.text_area(
    "Enter comment text",
    placeholder="Type a comment here...",
    height=150
)

predict_clicked = st.button("🚀 Predict", use_container_width=True)


def get_health_status():
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=10)
        if response.status_code == 200:
            return True, response.json()
        return False, None
    except Exception:
        return False, None


is_healthy, health_data = get_health_status()

if is_healthy:
    st.success(f"Backend connected: {health_data.get('status', 'ok')}")
else:
    st.warning("Backend not reachable. Check the API URL in the sidebar.")

if predict_clicked:
    if not comment.strip():
        st.error("Please enter some text before prediction.")
    else:
        try:
            with st.spinner("Calling ToxiGuard API..."):
                response = requests.post(
                    f"{API_BASE_URL}/predict",
                    json={"text": comment},
                    timeout=20
                )

            if response.status_code == 200:
                result = response.json()

                label = result.get("label", "unknown")
                confidence = result.get("confidence", 0.0)

                st.subheader("Prediction Result")

                if label == "toxic":
                    st.error(f"⚠️ Label: {label}")
                else:
                    st.success(f"✅ Label: {label}")

                st.metric("Confidence", f"{confidence:.2%}")

            else:
                st.error(f"API returned status code {response.status_code}")
                try:
                    st.json(response.json())
                except Exception:
                    st.text(response.text)

        except Exception as e:
            st.error(f"Request failed: {e}")