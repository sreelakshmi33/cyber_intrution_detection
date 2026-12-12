
import streamlit as st
import pickle
import numpy as np
import pymysql
from PIL import Image

# ---------------- DATABASE CONNECTION ----------------

conn = pymysql.connect(
    host='localhost',
    user='root',
    password='1234',
    db='cyber'
)
cursor = conn.cursor()


def main():

    # ---------------- PAGE CONFIGURATION ----------------

    st.set_page_config(
        page_title="Cyber Intrusion Detection",
        page_icon="🛡️",
        layout="centered"
    )

    # ---------------- CUSTOM CSS ----------------

    st.markdown("""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;600;700;800&family=Inter:wght@400;500;600;700&display=swap');

    .stApp {
        background: linear-gradient(135deg, #080d1b, #101b32, #08111f);
        color: #eaf2ff;
        font-family: 'Inter', sans-serif;
    }

    /* Main content */

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 850px;
    }

    /* Main heading */

    .main-title {
        font-family: 'Orbitron', sans-serif;
        text-align: center;
        font-size: 30px;
        font-weight: 800;
        color: #38bdf8;
        letter-spacing: 2px;
        text-shadow: 0px 0px 15px rgba(56,189,248,0.45);
        margin-bottom: 5px;
    }

    .sub-title {
        text-align: center;
        color: #94a3b8;
        font-size: 14px;
        margin-bottom: 25px;
        letter-spacing: 1px;
    }

    /* Input labels */

    label, .stMarkdown p {
        color: #dbeafe !important;
        font-family: 'Inter', sans-serif;
    }

    /* Input boxes */

    div[data-baseweb="input"] input {
        background-color: #17243a !important;
        color: #ffffff !important;
        border: 1px solid #334c6b !important;
        border-radius: 9px !important;
    }

    div[data-baseweb="select"] > div {
        background-color: #17243a !important;
        color: white !important;
        border: 1px solid #334c6b !important;
        border-radius: 9px !important;
    }

    div[data-baseweb="select"] span {
        color: white !important;
    }

    /* Number input buttons */

    button[data-testid="stNumberInputStepDown"],
    button[data-testid="stNumberInputStepUp"] {
        color: #38bdf8 !important;
    }

    /* Slider */

    div[data-testid="stSlider"] {
        color: #38bdf8;
    }

    /* Predict button */

    div.stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #0284c7, #2563eb);
        color: white;
        border: none;
        border-radius: 10px;
        height: 48px;
        font-family: 'Inter', sans-serif;
        font-weight: 700;
        font-size: 16px;
        transition: 0.3s;
    }

    div.stButton > button:hover {
        background: linear-gradient(90deg, #2563eb, #06b6d4);
        color: white;
        box-shadow: 0px 0px 18px rgba(56,189,248,0.4);
        border: none;
    }

    /* Attack detected result */

    .attack-box {
        background: linear-gradient(135deg, #3b101b, #641b2b);
        border: 1px solid #ef4444;
        border-radius: 14px;
        padding: 25px;
        text-align: center;
        margin-top: 25px;
        box-shadow: 0px 0px 20px rgba(239,68,68,0.2);
    }

    .attack-icon {
        font-size: 42px;
    }

    .attack-title {
        color: #ff6b6b;
        font-family: 'Orbitron', sans-serif;
        font-size: 23px;
        font-weight: 700;
    }

    .attack-text {
        color: #fecaca;
        font-size: 14px;
    }

    /* Safe result */

    .safe-box {
        background: linear-gradient(135deg, #092e2a, #10513d);
        border: 1px solid #22c55e;
        border-radius: 14px;
        padding: 25px;
        text-align: center;
        margin-top: 25px;
        box-shadow: 0px 0px 20px rgba(34,197,94,0.2);
    }

    .safe-icon {
        font-size: 42px;
    }

    .safe-title {
        color: #4ade80;
        font-family: 'Orbitron', sans-serif;
        font-size: 23px;
        font-weight: 700;
    }

    .safe-text {
        color: #bbf7d0;
        font-size: 14px;
    }

    /* Image */

    img {
        border-radius: 15px;
    }

    /* Footer */

    .footer {
        text-align: center;
        color: #64748b;
        font-size: 12px;
        margin-top: 40px;
    }

    </style>
    """, unsafe_allow_html=True)


    # ---------------- HEADER ----------------

    st.markdown("""
    <div class="main-title">
        🛡️ CYBER INTRUSION DETECTION
    </div>

    <div class="sub-title">
        MACHINE LEARNING BASED NETWORK SECURITY SYSTEM
    </div>
    """, unsafe_allow_html=True)

    img = Image.open('intrution.jpg')
    st.image(img, width=700)

    st.markdown("### 🔍 Enter Network Details")
    st.caption("Provide the network session information to analyze potential intrusions.")

    # ---------------- USER INPUTS ----------------

    Network_pkt_size = st.number_input(
        'Enter the network packet size:'
    )

    Network_protocol = st.selectbox(
        'Select Protocol',
        ['TCP', 'UDP', 'ICMP']
    )

    Login_attempts = st.number_input(
        'Enter the Total number of login attempts:'
    )

    Session_duration = st.number_input(
        'Enter the session duration (s):'
    )

    Encryption = st.selectbox(
        'Enter the Encryption Method:',
        ['AES', 'DES']
    )

    st.caption("Enter an IP reputation score between 0 and 1.")

    ip_score = st.slider(
        "IP Reputation Score",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.01
    )

    Failed_login_count = st.number_input(
        "Enter the total number of failed logins",
        min_value=0
    )

    Browser = st.selectbox(
        'Select browser',
        ['Chrome', 'Firefox', 'Opera', 'Edge']
    )

    # ---------------- LOAD MODELS ----------------

    encoded_brow = pickle.load(
        open('browser_encoder.sav', 'rb')
    )

    encoded_encry = pickle.load(
        open('encryp.sav', 'rb')
    )

    encoded_np = pickle.load(
        open('networkpro.sav', 'rb')
    )

    clf = pickle.load(
        open('nbproject1.sav', 'rb')
    )

    # ---------------- PREDICTION BUTTON ----------------

    st.markdown("---")

    pred = st.button('🔍 ANALYZE NETWORK TRAFFIC')

    if pred:

        encry_value = encoded_encry.transform([[Encryption]])[0]

        np_value = encoded_np.transform([[Network_protocol]])[0]

        brow_value = encoded_brow.transform([[Browser]])[0]

        feature = np.concatenate([
            np.atleast_1d(Network_pkt_size),
            np.atleast_1d(np_value),
            np.atleast_1d(Login_attempts),
            np.atleast_1d(Session_duration),
            np.atleast_1d(encry_value),
            np.atleast_1d(ip_score),
            np.atleast_1d(Failed_login_count),
            np.atleast_1d(brow_value)
        ]).reshape(1, -1)

        print("Feature shape:", feature.shape)
        print("Model expects:", clf.n_features_in_)
        print("Feature:", feature)

        if feature.shape[1] != clf.n_features_in_:

            st.error(
                "Feature count mismatch. Check training and encoding."
            )

        else:

            result = clf.predict(feature)
            result = int(result[0])

            # ---------------- RESULT DISPLAY ----------------

            if result == 0:

                st.markdown("""
                <div class="safe-box">
                    <div class="safe-icon">🟢 🛡️</div>
                    <div class="safe-title">NO ATTACK DETECTED</div>
                    <p class="safe-text">
                        The model classified this network session
                        as normal traffic.
                    </p>
                </div>
                """, unsafe_allow_html=True)

            else:

                st.markdown("""
                <div class="attack-box">
                    <div class="attack-icon">⚠️ 🚨</div>
                    <div class="attack-title">ATTACK DETECTED</div>
                    <p class="attack-text">
                        Warning! The model classified this network
                        session as suspicious traffic.
                    </p>
                </div>
                """, unsafe_allow_html=True)

            # ---------------- MYSQL INSERT ----------------

            q1 = """
            INSERT INTO cyber_intrusion_rec
            (network_packet_size, network_protocol, login_attempts,
            session_duration, encryption_method, ip_reputation_score,
            failed_login_count, browser_type, attack_detected)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            values = (
                Network_pkt_size,
                Network_protocol,
                Login_attempts,
                Session_duration,
                Encryption,
                ip_score,
                Failed_login_count,
                Browser,
                result
            )

            cursor.execute(q1, values)
            conn.commit()

            st.success("✅ Prediction details saved successfully!")

    # ---------------- FOOTER ----------------

    st.markdown("""
    <div class="footer">
        CYBER INTRUSION DETECTION SYSTEM
        <br>
        Powered by Machine Learning | Gaussian Naive Bayes
    </div>
    """, unsafe_allow_html=True)


main()
