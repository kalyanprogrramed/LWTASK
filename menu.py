# main_app.py

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import requests
import random
import time
from datetime import date
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

# --- Library Imports with Error Handling ---
# It's good practice to handle potential import errors for optional libraries.
try:
    import pywhatkit
    import pyautogui
    from twilio.rest import Client
    from instagrapi import Client as InstaClient
    from openai import OpenAI
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    from PIL import Image
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LinearRegression, Ridge, Lasso
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.preprocessing import StandardScaler
    from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
    import matplotlib.pyplot as plt
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Dense
except ImportError as e:
    st.error(f"A required library is not installed. Please run 'pip install ...' for the missing library. Error: {e}")
    st.stop()

# --- Page Configuration (should be the first Streamlit command) ---
st.set_page_config(page_title="All-in-One Portfolio & Tools", layout="wide")

# --- Global Custom CSS for Styling ---
st.markdown("""
<style>
    /* Main app background */
    .main {
        background-color: #0E1117;
        color: #FAFAFA;
    }
    /* Main title style */
    h1, h2, h3, h4, h5, h6 {
        color: #BB86FC; /* A nice purple color */
    }
    /* Main content box for portfolio */
    .main-content {
        background-color: #1E1E2E;
        padding: 2rem;
        border-radius: 10px;
        border: 1px solid #3A3A5A;
    }
    /* Bold text within the content box */
    .main-content strong {
        color: #BB86FC;
    }
    /* Tab styles */
    .stTabs [data-baseweb="tab-list"] {
		gap: 24px;
	}
	.stTabs [data-baseweb="tab"] {
		height: 50px;
        white-space: pre-wrap;
		background-color: transparent;
		border-radius: 4px 4px 0px 0px;
		gap: 1px;
		padding-top: 10px;
		padding-bottom: 10px;
    }
    /* Active tab style */
	.stTabs [aria-selected="true"] {
  		background-color: #1E1E2E;
        color: #BB86FC;
        font-weight: bold;
	}
    /* Style for Streamlit buttons */
    .stButton>button {
        border: 2px solid #BB86FC;
        background-color: transparent;
        color: #BB86FC;
        border-radius: 10px;
    }
    .stButton>button:hover {
        background-color: #BB86FC;
        color: #1E1E2E;
        border-color: #BB86FC;
    }
    /* Style for form submit buttons */
    .stForm .stButton>button {
        background-color: #BB86FC;
        color: #1E1E2E;
    }
    .stForm .stButton>button:hover {
        background-color: transparent;
        color: #BB86FC;
    }

</style>
""", unsafe_allow_html=True)


# ==============================================================================
# --- SECTION 1: PORTFOLIO APP ---
# ==============================================================================

def app_portfolio():
    """Displays the portfolio page."""
    
    # --- HEADER SECTION ---
    st.title("Kalyan Singh Rathore's Portfolio")

    st.write("---") # Divider

    # --- MAIN CONTENT ---
    with st.container():
        # Using columns to create the layout, but without the image column
        text_column = st.columns(1)[0] # Get the first (and only) column
        
        with text_column:
            st.markdown("""
            <div class="main-content">
                <h2>Hi, I'm Kalyan Singh Rathore</h2>
                <p>A passionate tech enthusiast and a <strong>BTech</strong> student at <strong>Arya Institute of Engineering, Technology & Management, Jaipur</strong>.</p>
                <p>My journey is focused on bridging the gap between cutting-edge <strong>AI</strong> and robust <strong>DevOps</strong> practices to build smarter, automated systems.</p>
                <p>I specialize in <strong>Python</strong>, <strong>Machine Learning</strong>, <strong>Generative AI</strong>, and <strong>Linux</strong>-based automation.</p>
            </div>
            """, unsafe_allow_html=True)

    st.write("") # Add some space

    # --- TABS FOR NAVIGATION ---
    tab1, tab2, tab3, tab4 = st.tabs(["About Me", "Skills & Tools", "Projects", "Contact Me"])

    with tab1:
        st.header("Professional Summary")
        st.write(
            """
            As a dedicated and forward-thinking B.Tech student, I am deeply invested in the intersection of software development, artificial intelligence, and system administration. My academic and personal projects have provided me with a solid foundation in Python programming, machine learning model development, and the principles of CI/CD and automation. I am driven by a desire to solve complex problems and am constantly seeking to expand my knowledge in emerging technologies. My goal is to leverage my skills to contribute to innovative projects that push the boundaries of technology.
            """
        )
        
        st.write("---")

        st.header("Education")
        st.subheader("BTech in Computer Science")
        st.write("**Arya Institute of Engineering, Technology & Management, Jaipur**")
        st.write("2023 - 2027")
        st.write("*Relevant Coursework: Data Structures & Algorithms, Database Management Systems, AI/ML, Cloud Computing*")

        st.write("---")

        st.header("Experience")
        st.subheader("Summer Intern")
        st.write("**LinuxWorld Informatics Pvt. Ltd.**")
        st.write("July 2025 - August 2025")
        st.write(
            """
            - Developed automation scripts using Python and Ansible to streamline infrastructure provisioning.
            - Participated in a team project to build a CI/CD pipeline for a web application using Jenkins and Docker.
            - Gained hands-on experience with cloud platforms like AWS and virtualization tools like Kubernetes.
            """
        )


    with tab2:
        st.header("Technical Skills")
        st.write(
            """
            - **Languages**: Python, SQL, Bash Scripting
            - **Libraries & Frameworks**: Scikit-learn, TensorFlow, Keras, Pandas, NumPy, Streamlit
            - **DevOps & Automation**: Docker, Git, GitHub Actions, Jenkins (Basic)
            - **Cloud & OS**: Linux (Ubuntu, CentOS), AWS (EC2, S3 - Basic)
            - **Databases**: MySQL, PostgreSQL
            """
        )

    with tab3:
        st.header("My Projects")
        st.subheader("Project 1: Automated Sentiment Analysis Pipeline")
        st.write(
            """
            - Developed a machine learning model to classify text sentiment with 92% accuracy.
            - Built a CI/CD pipeline using GitHub Actions to automatically test and deploy the model as a REST API using Flask.
            - Containerized the application using Docker for consistent deployment across environments.
            """
        )
        st.subheader("Project 2: Personal Portfolio Website")
        st.write(
            """
            - Designed and built this interactive personal portfolio using Streamlit to showcase my skills and projects.
            - Utilized custom CSS to create a unique and professional user interface.
            """
        )

    with tab4:
        st.header("Get In Touch")
        st.write("Feel free to reach out to me via email or connect with me on LinkedIn.")
        st.write("Email: `kalyan.s.rathore@email.com`")
        st.write("LinkedIn: `linkedin.com/in/kalyan-singh-rathore`")


# ==============================================================================
# --- SECTION 2: PYTHON AUTOMATION TASKS ---
# ==============================================================================

def app_python_tasks():
    """Main function to handle the routing for Python automation apps."""
    
    st.sidebar.title("Python Tasks")
    st.sidebar.markdown("Select an application from the dropdown below.")
    
    # --- App Definitions ---
    APPS = {
        "WhatsApp Sender": app_whatsapp_sender,
        "Twilio Voice Call": app_twilio_call,
        "Gmail Sender": app_gmail_sender,
        "Instagram Poster": app_instagram_poster,
        "Twilio SMS Sender": app_twilio_sms,
        "LinkedIn Poster": app_linkedin_poster,
        "Honest AI Chatbot": app_honest_ai,
        "Google Search": app_google_search,
        "Pixel Art Generator": app_pixel_art_generator,
    }

    selection = st.sidebar.selectbox("Go to", list(APPS.keys()))

    # --- Run the selected app function ---
    app_function = APPS[selection]
    app_function()

    st.sidebar.markdown("---")
    st.sidebar.info(
        "This is a multi-app dashboard combining several automation tools."
    )

# --- Individual App Functions for Python Tasks ---

def app_whatsapp_sender():
    st.header("WhatsApp Instant Auto-Sender")
    st.markdown("Send instant WhatsApp messages with auto-send.")
    st.warning("This tool will take control of your mouse and keyboard to automate sending.")

    with st.form("whatsapp_form"):
        phone_number = st.text_input("Recipient's Phone Number", placeholder="Start with country code, e.g., +91")
        message = st.text_area("Message to Send")
        submitted = st.form_submit_button("Send Instantly")

        if submitted:
            if not phone_number or not message:
                st.warning("Please provide both a phone number and a message.")
            else:
                try:
                    with st.spinner("Opening WhatsApp Web and sending message... Please wait."):
                        pywhatkit.sendwhatmsg_instantly(phone_number, message, wait_time=15, tab_close=True)
                        time.sleep(12) 
                        pyautogui.press("enter")
                    st.success("Message sent successfully!")
                except Exception as e:
                    st.error(f"An error occurred: {e}")
                    st.info("Common issues: Is WhatsApp Web linked? Is the phone number correct?")

def app_twilio_call():
    st.header("Make a Phone Call with Twilio")
    st.markdown("Initiate a phone call that speaks a message to the recipient.")
    
    st.subheader("Twilio Credentials")
    st.info("Enter your Twilio credentials below. You can find these on your Twilio dashboard.")
    account_sid = st.text_input("Twilio Account SID", type="password", key="call_sid")
    auth_token = st.text_input("Twilio Auth Token", type="password", key="call_token")
    twilio_number = st.text_input("Your Twilio Phone Number", placeholder="e.g., +1234567890", key="call_num")

    with st.form("call_form"):
        to_number = st.text_input("Recipient's Phone Number", placeholder="e.g., +919876543210")
        speak_text = st.text_area("What should the call say?")
        submitted = st.form_submit_button("Make Call")

        if submitted:
            if not all([account_sid, auth_token, twilio_number, to_number, speak_text]):
                st.warning("Please fill in all fields.")
            else:
                try:
                    with st.spinner("Initiating call..."):
                        client = Client(account_sid, auth_token)
                        twiml_message = f"<Response><Say>{speak_text}</Say></Response>"
                        client.calls.create(
                            twiml=twiml_message,
                            to=to_number,
                            from_=twilio_number
                        )
                    st.success("Call initiated successfully!")
                except Exception as e:
                    st.error(f"Error making call: {e}")

def app_gmail_sender():
    st.header("Send Email via Gmail")
    st.markdown("Send an email, with an optional attachment, using your Gmail account.")

    st.subheader("Gmail Credentials")
    st.info("You must use a Google 'App Password' for this to work, not your regular password.")
    sender_email = st.text_input("Your Gmail Address", placeholder="your.email@gmail.com")
    app_password = st.text_input("Your Gmail App Password", type="password")
    
    with st.form("email_form"):
        receiver_email = st.text_input("Receiver Email", placeholder="recipient@example.com")
        subject = st.text_input("Subject")
        message = st.text_area("Message Body")
        uploaded_file = st.file_uploader("Attach a file (optional)")
        submitted = st.form_submit_button("Send Email")

        if submitted:
            if not all([sender_email, app_password, receiver_email, subject, message]):
                st.warning("Please fill in all required fields.")
            else:
                try:
                    with st.spinner("Building and sending email..."):
                        msg = MIMEMultipart()
                        msg["From"] = sender_email
                        msg["To"] = receiver_email
                        msg["Subject"] = subject
                        msg.attach(MIMEText(message, "plain"))

                        if uploaded_file is not None:
                            part = MIMEBase("application", "octet-stream")
                            part.set_payload(uploaded_file.read())
                            encoders.encode_base64(part)
                            part.add_header("Content-Disposition", f"attachment; filename={uploaded_file.name}")
                            msg.attach(part)
                        
                        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                            server.login(sender_email, app_password)
                            server.send_message(msg)
                    st.success("Email sent successfully!")
                except Exception as e:
                    st.error(f"Failed to send email: {e}")

def app_instagram_poster():
    st.header("Instagram Photo Uploader")
    st.markdown("Post a photo with a caption directly to your Instagram account.")

    st.subheader("Instagram Login")
    username = st.text_input("Instagram Username")
    password = st.text_input("Instagram Password", type="password")
    
    with st.form("insta_form"):
        uploaded_file = st.file_uploader("Upload an image (JPG only)", type=["jpg", "jpeg"])
        caption = st.text_area("Write a caption")
        submitted = st.form_submit_button("Post to Instagram")

        if submitted:
            if not all([username, password, uploaded_file]):
                st.warning("Please provide your login details and upload a photo.")
            else:
                temp_file_path = "temp_image.jpg"
                try:
                    with st.spinner("Logging in and posting to Instagram..."):
                        with open(temp_file_path, "wb") as f:
                            f.write(uploaded_file.getbuffer())
                        
                        cl = InstaClient()
                        cl.login(username, password)
                        cl.photo_upload(temp_file_path, caption)
                    st.success("Successfully posted to Instagram!")
                except Exception as e:
                    st.error(f"Failed to post: {e}")
                finally:
                    if os.path.exists(temp_file_path):
                        os.remove(temp_file_path)

def app_twilio_sms():
    st.header("SMS Sender with Twilio")
    st.markdown("Send a simple text message (SMS) to any phone number.")

    st.subheader("Twilio Credentials")
    st.info("Enter your Twilio credentials below. These can be the same as the Call app.")
    account_sid = st.text_input("Twilio Account SID", type="password", key="sms_sid")
    auth_token = st.text_input("Twilio Auth Token", type="password", key="sms_token")
    twilio_number = st.text_input("Your Twilio Phone Number", placeholder="e.g., +1234567890", key="sms_num")

    with st.form("sms_form"):
        to_number = st.text_input("Recipient's Phone Number", placeholder="e.g., +919876543210")
        message_body = st.text_area("Enter your message")
        submitted = st.form_submit_button("Send SMS")
        
        if submitted:
            if not all([account_sid, auth_token, twilio_number, to_number, message_body]):
                st.warning("Please fill in all fields.")
            else:
                try:
                    with st.spinner("Sending SMS..."):
                        client = Client(account_sid, auth_token)
                        client.messages.create(
                            body=message_body,
                            from_=twilio_number,
                            to=to_number
                        )
                    st.success("Message sent!")
                except Exception as e:
                    st.error(f"Error sending SMS: {e}")

def app_linkedin_poster():
    st.header("Post to LinkedIn")
    st.markdown("Share a text post to your LinkedIn profile.")

    st.subheader("LinkedIn Credentials")
    st.info("You need to provide a valid Access Token from your LinkedIn Developer App.")
    access_token = st.text_input("Your LinkedIn Access Token", type="password")

    with st.form("linkedin_form"):
        message = st.text_area("Write your LinkedIn post content")
        submitted = st.form_submit_button("Post to LinkedIn")

        if submitted:
            if not access_token or not message:
                st.warning("Please provide your Access Token and a message to post.")
            else:
                with st.spinner("Posting to LinkedIn..."):
                    try:
                        headers = {
                            "Authorization": f"Bearer {access_token}",
                            "Content-Type": "application/json",
                            "X-Restli-Protocol-Version": "2.0.0",
                            "LinkedIn-Version": "202305"
                        }
                        profile_response = requests.get("https://api.linkedin.com/v2/me", headers=headers)
                        profile_response.raise_for_status()
                        user_id = profile_response.json()['id']

                        post_data = {
                            "author": f"urn:li:person:{user_id}",
                            "lifecycleState": "PUBLISHED",
                            "specificContent": {
                                "com.linkedin.ugc.ShareContent": {
                                    "shareCommentary": {"text": message},
                                    "shareMediaCategory": "NONE"
                                }
                            },
                            "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}
                        }
                        post_response = requests.post("https://api.linkedin.com/v2/ugcPosts", headers=headers, json=post_data)
                        post_response.raise_for_status()
                        st.success("Successfully posted to LinkedIn!")
                    except requests.exceptions.HTTPError as e:
                        st.error("Failed to post: An HTTP error occurred.")
                        st.json(e.response.json())
                    except Exception as e:
                        st.error(f"An unexpected error occurred: {e}")

def app_honest_ai():
    st.header("The Honest AI Chatbot")
    st.markdown("Ask the AI anything. This demo is set up to be an echobot.")

    st.subheader("API Credentials")
    st.info("This tool uses the Gemini API via the OpenAI SDK wrapper.")
    api_key = st.text_input("Enter your API Key", type="password")

    with st.form("ai_form"):
        user_input = st.text_area("Your Message", placeholder="e.g., Hello, world!")
        submitted = st.form_submit_button("Ask Honest AI")

        if submitted:
            if not api_key:
                st.warning("Please enter your API key.")
            elif not user_input:
                st.warning("Please enter a message.")
            else:
                with st.spinner("Thinking..."):
                    try:
                        client = OpenAI(
                            api_key=api_key,
                            base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
                        )
                        messages = [
                            {"role": "system", "content": "You are an echobot AI assistant. Your job is to respond by sending the same message back to the user."},
                            {"role": "user", "content": user_input}
                        ]
                        response = client.chat.completions.create(
                            model="gemini-1.5-flash",
                            messages=messages
                        )
                        ai_response = response.choices[0].message.content
                        st.success("Honest AI Responds:")
                        st.markdown(f"> {ai_response}")
                    except Exception as e:
                        st.error(f"An error occurred: {e}")

def app_google_search():
    st.header("Google Custom Search")
    st.markdown("Use the Google Custom Search API to find information on the web.")

    st.subheader("Google API Credentials")
    st.info("You'll need a Google API Key and a Custom Search Engine (CSE) ID.")
    api_key = st.text_input("Enter your Google API Key", type="password")
    cse_id = st.text_input("Enter your CSE ID", type="password")

    query = st.text_input("Enter your search query:")

    if st.button("Search"):
        if not all([api_key, cse_id, query]):
            st.warning("Please fill in all fields before searching.")
        else:
            with st.spinner("Searching..."):
                try:
                    service = build("customsearch", "v1", developerKey=api_key)
                    res = service.cse().list(q=query, cx=cse_id, num=10).execute()
                    results = res.get("items", [])
                    
                    if not results:
                        st.warning("No results found.")
                    else:
                        st.subheader("Top Search Results:")
                        for i, item in enumerate(results, 1):
                            st.markdown(f"### {i}. [{item.get('title')}]({item.get('link')})")
                            st.write(item.get("snippet"))
                            st.write("---")
                except HttpError as e:
                    st.error(f"An API error occurred: {e}")
                    st.json(e.content)
                except Exception as e:
                    st.error(f"An unexpected error occurred: {e}")

def app_pixel_art_generator():
    st.header("Create Your Own Pixel Art")
    st.markdown("This app generates a colorful pixelated image based on your specifications.")

    with st.form("pixel_art_form"):
        st.subheader("Settings")
        width = st.slider("Image Width (pixels)", 4, 64, 16)
        height = st.slider("Image Height (pixels)", 4, 64, 16)
        scale = st.slider("Pixel Scale (zoom factor)", 5, 50, 20)
        submitted = st.form_submit_button("Generate Image")

        if submitted:
            with st.spinner("Generating your pixel masterpiece..."):
                try:
                    img = Image.new('RGB', (width, height))
                    for x in range(width):
                        for y in range(height):
                            color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
                            img.putpixel((x, y), color)
                    
                    scaled_img = img.resize((width * scale, height * scale), Image.NEAREST)
                    st.image(scaled_img, caption="Your Generated Pixel Art", use_column_width=True)
                    
                    file_path = "pixel_art.png"
                    scaled_img.save(file_path)
                    with open(file_path, "rb") as file:
                        st.download_button(
                            label="Download Image",
                            data=file,
                            file_name="my_pixel_art.png",
                            mime="image/png"
                        )
                    st.success("Image generated! Use the button above to download it.")
                except Exception as e:
                    st.error(f"An error occurred: {e}")


# ==============================================================================
# --- SECTION 3: AI / ML TASKS ---
# ==============================================================================

def aiml_predict_marks():
    st.header("Predict Marks based on Study Hours")
    MODEL_PATH = "marks_predictor.model"
    
    st.info("This tab requires a pre-trained model file named `marks_predictor.model` in the same directory.")

    def load_model(path):
        return joblib.load(path) if os.path.exists(path) else None

    model = load_model(MODEL_PATH)
    if model:
        st.success("Marks Predictor model loaded successfully!")
        hrs = st.text_input("Enter number of study hours:")
        if hrs:
            try:
                prediction = model.predict([[float(hrs)]])[0]
                st.metric(label="Predicted Marks", value=f"{prediction:.2f} / 100")
            except Exception as e:
                st.error(f"Prediction error: {e}")
    else:
        st.warning(f"Model file `{MODEL_PATH}` not found.")

def aiml_train_model():
    st.header("Train Your Own Regression Model from CSV")
    uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

    if uploaded_file:
        try:
            df = pd.read_csv(uploaded_file)
            st.write("Uploaded Data Preview:")
            st.dataframe(df.head())

            columns = df.columns.tolist()
            target_col = st.selectbox("Select Target Column", columns)
            feature_cols = st.multiselect("Select Feature Columns", [c for c in columns if c != target_col])

            if target_col and feature_cols:
                model_choice = st.selectbox("Choose Algorithm", ["Linear Regression", "Ridge", "Lasso", "Random Forest"])
                use_scaling = st.checkbox("Normalize Features (StandardScaler)")

                if st.button("Train Model"):
                    X = df[feature_cols]
                    y = df[target_col]
                    X = X.fillna(X.mean(numeric_only=True))
                    y = y.fillna(y.mean())

                    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

                    if use_scaling:
                        scaler = StandardScaler()
                        X_train = scaler.fit_transform(X_train)
                        X_test = scaler.transform(X_test)

                    model_map = {
                        "Linear Regression": LinearRegression(), "Ridge": Ridge(),
                        "Lasso": Lasso(), "Random Forest": RandomForestRegressor()
                    }
                    model = model_map[model_choice]
                    model.fit(X_train, y_train)
                    y_pred = model.predict(X_test)

                    st.success(f"Model trained with R² score: {r2_score(y_test, y_pred):.4f}")
                    st.write(f"MAE: {mean_absolute_error(y_test, y_pred):.4f}")
                    st.write(f"MSE: {mean_squared_error(y_test, y_pred):.4f}")

                    fig, ax = plt.subplots()
                    ax.scatter(y_test, y_pred)
                    ax.set(xlabel="Actual Values", ylabel="Predicted Values", title="Actual vs. Predicted")
                    st.pyplot(fig)
                    
                    model_bytes = joblib.dump(model, "trained_model.model")
                    st.download_button("Download Trained Model", data=open("trained_model.model", "rb"), file_name="trained_model.model")

        except Exception as e:
            st.error(f"Error processing file: {e}")

def aiml_upload_model():
    st.header("Upload Pretrained Model & Predict")
    uploaded_model_file = st.file_uploader("Upload your .model file", type=["model"])

    if uploaded_model_file:
        try:
            model = joblib.load(uploaded_model_file)
            st.success("Model loaded for prediction!")
            
            st.markdown("### Enter Input Features")
            n_features = model.n_features_in_
            input_values = [st.number_input(f"Feature {i+1}", value=0.0, key=f"feat_{i}") for i in range(n_features)]

            if st.button("Predict Using Uploaded Model"):
                prediction = model.predict([input_values])[0]
                st.metric(label="Prediction", value=f"{prediction:.2f}")
        except Exception as e:
            st.error(f"Prediction failed: {e}")

def aiml_salary_prediction():
    st.header("Salary Prediction based on Experience")
    st.info("This tab requires a `SalaryData.csv` file in the same directory.")
    
    if os.path.exists("SalaryData.csv"):
        dataset = pd.read_csv("SalaryData.csv")
        model = LinearRegression().fit(dataset[['YearsExperience']], dataset[['Salary']])
        
        years = st.number_input("Enter Years of Experience:", min_value=0.0, max_value=50.0, step=0.1)
        if st.button("Predict Salary"):
            result = model.predict([[years]])[0][0]
            st.success(f"Estimated Salary: ₹{result:,.2f}")
    else:
        st.error("`SalaryData.csv` not found.")

def aiml_titanic_survival():
    st.header("Titanic Survival Prediction using Deep Learning")
    st.info("This tab requires a `Titanic-Dataset.csv` file in the same directory.")
    
    if os.path.exists("Titanic-Dataset.csv"):
        try:
            dataset = pd.read_csv("Titanic-Dataset.csv")
            y = dataset['Survived']
            x_raw = dataset[['Pclass', 'Sex', 'Age', 'SibSp', 'Parch']]

            def ageupdate(data):
                age, pclass = data
                return {1: 38, 2: 29, 3: 25}.get(pclass, 29) if pd.isnull(age) else age

            x_raw['Age'] = x_raw[['Age', 'Pclass']].apply(ageupdate, axis=1)
            x_encoded = pd.get_dummies(x_raw, columns=['Pclass', 'Sex', 'SibSp', 'Parch'], dummy_na=False)
            
            scaler = StandardScaler().fit(x_encoded)
            x_scaled = scaler.transform(x_encoded)

            model = Sequential([
                Dense(32, activation='relu', input_shape=(x_encoded.shape[1],)),
                Dense(16, activation='relu'),
                Dense(1, activation='sigmoid')
            ])
            model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
            model.fit(x_scaled, y, epochs=15, batch_size=32, verbose=0)

            st.subheader("Passenger Information")
            pclass = st.selectbox("Passenger Class", [1, 2, 3])
            sex = st.selectbox("Gender", ["male", "female"])
            age = st.slider("Age", 0, 80, 25)
            sibsp = st.selectbox("Siblings/Spouses Aboard", list(range(9)))
            parch = st.selectbox("Parents/Children Aboard", list(range(7)))

            if st.button("Predict Survival"):
                input_data = pd.DataFrame([{
                    'Age': age, 'Pclass_1': pclass==1, 'Pclass_2': pclass==2, 'Pclass_3': pclass==3,
                    'Sex_female': sex=='female', 'Sex_male': sex=='male',
                    **{f'SibSp_{i}': sibsp==i for i in range(9)},
                    **{f'Parch_{i}': parch==i for i in range(7)}
                }])
                input_aligned = input_data.reindex(columns=x_encoded.columns, fill_value=0)
                input_scaled = scaler.transform(input_aligned)
                
                prediction = model.predict(input_scaled)[0][0]
                result = "Survived" if prediction > 0.5 else "Did Not Survive"
                st.success(f"Prediction: {result} (Probability: {prediction:.2f})")
        except Exception as e:
            st.error(f"An error occurred in the Titanic app: {e}")
    else:
        st.error("`Titanic-Dataset.csv` not found.")

def aiml_house_price_predictor():
    st.header("House Price Predictor – Pro Edition")
    st.markdown("Estimate market value based on multiple features.")

    data = pd.DataFrame({
        'House Size': [500, 750, 1000, 1500, 2000, 2500, 3000, 4000],
        'Price': [800000, 1200000, 1600000, 2500000, 3500000, 4300000, 5300000, 7000000]
    })
    model = LinearRegression().fit(data[['House Size']], data['Price'])

    col1, col2, col3 = st.columns(3)
    with col1:
        city = st.selectbox("City", ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Jaipur"])
        input_size = st.number_input("House Size (sqft)", 100, 10000, 1000, 50)
        bhk = st.selectbox("BHK", [1, 2, 3, 4, 5])
    with col2:
        house_style = st.selectbox("House Style", ["Modern", "Contemporary", "Luxury"])
        location_type = st.selectbox("Location", ["City Center", "Suburban", "Rural"])
        quality = st.selectbox("Construction Quality", ["Standard", "Premium", "Luxury"])
    with col3:
        property_age = st.slider("Property Age (years)", 0, 50, 5)
        car_parking = st.slider("Car Parking Spaces", 0, 5, 1)
        garden = st.checkbox("Garden")

    style_mult = {"Modern": 1.10, "Contemporary": 1.12, "Luxury": 1.25}
    loc_weight = {"City Center": 1.25, "Suburban": 1.10, "Rural": 0.90}
    qual_weight = {"Standard": 1.00, "Premium": 1.15, "Luxury": 1.30}
    city_mult = {"Mumbai": 1.5, "Delhi": 1.4, "Bengaluru": 1.3, "Hyderabad": 1.25, "Jaipur": 1.05}

    base_price = model.predict([[input_size]])[0]
    extra_price = bhk * 100000 + car_parking * 50000 + (120000 if garden else 0)
    age_penalty = (property_age / 100) * base_price
    
    final_price = (base_price + extra_price - age_penalty) * style_mult[house_style] * \
                      loc_weight[location_type] * qual_weight[quality] * city_mult[city]

    st.subheader("Final Estimated Price")
    st.success(f"Estimated Price in {city}: ₹ {int(final_price):,}")
    with st.expander("View Detailed Breakdown"):
        st.write(f"- Base Price (from size): ₹ {int(base_price):,}")
        st.write(f"- Feature Add-ons: ₹ {int(extra_price):,}")
        st.write(f"- Depreciation (Age): -₹ {int(age_penalty):,}")
        st.write(f"- Location & Quality Multiplier: x{style_mult[house_style] * loc_weight[location_type] * qual_weight[quality] * city_mult[city]:.2f}")

def app_aiml_tasks():
    """Main function to handle the AIML dashboard with a sidebar selector."""
    st.sidebar.title("AI / ML Tasks")
    st.sidebar.markdown("Select an application from the dropdown below.")
    
    AIML_APPS = {
        "Predict Marks": aiml_predict_marks,
        "Train Your Model": aiml_train_model,
        "Upload Model to Predict": aiml_upload_model,
        "Salary Prediction": aiml_salary_prediction,
        "Titanic Survival Prediction": aiml_titanic_survival,
        "House Price Predictor": aiml_house_price_predictor,
    }

    selection = st.sidebar.selectbox("Go to", list(AIML_APPS.keys()), key="aiml_select")
    
    app_function = AIML_APPS[selection]
    app_function()

    st.sidebar.markdown("---")
    st.sidebar.info(
        "This is a multi-app dashboard for various machine learning tasks."
    )


# ==============================================================================
# --- MAIN APP ROUTER ---
# ==============================================================================

st.sidebar.title("Main Menu")
main_choice = st.sidebar.radio("Choose Section", ["Portfolio", "Python Tasks", "AI / ML Tasks"])

if main_choice == "Portfolio":
    app_portfolio()
elif main_choice == "Python Tasks":
    app_python_tasks()
elif main_choice == "AI / ML Tasks":
    app_aiml_tasks()
