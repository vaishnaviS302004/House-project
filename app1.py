!pip install -q gradio numpy matplotlib pandas

import gradio as gr
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

history = []

# ---------------- LOGIN ----------------
def login(name, password, role):
    if name and password:
        return (
            gr.update(visible=False),
            gr.update(visible=True),
            f"Welcome {name} | {role}"
        )
    return gr.update(), gr.update(), "Invalid Login"


# ---------------- HOUSE PRICE MODEL ----------------
def predict(area, bedrooms, bathrooms, kitchen, location):

    bedrooms = int(bedrooms)
    bathrooms = int(bathrooms)

    base_price = (
        area * 3000 +
        bedrooms * 75000 +
        bathrooms * 50000 +
        kitchen * 65000 +
        location * 150000
    )

    price = base_price * np.random.uniform(0.96, 1.07)
    confidence = round(np.random.uniform(0.91, 0.98), 2)

    score = (location + kitchen + bedrooms + bathrooms) / 4

    grade = "HIGH VALUE" if score > 8 else "MEDIUM VALUE" if score > 6 else "LOW VALUE"

    history.append([area, bedrooms, bathrooms, kitchen, location, price])

    labels = ["Area","Bed","Bath","Kitchen","Location"]
    values = [area/1000, bedrooms, bathrooms, kitchen, location]

    fig, ax = plt.subplots()
    ax.plot(labels, values, marker='o')
    ax.set_title("House Feature Impact Analysis")

    # ---------------- REPORT ----------------
    report = f"""
🏡 HOUSE PRICE PREDICTION REPORT

────────────────────────────
PROPERTY DETAILS
────────────────────────────
Area: {area} sq ft  
Bedrooms: {bedrooms}  
Bathrooms: {bathrooms}  
Kitchen Rating: {kitchen}/5  
Location Score: {location}/10  

────────────────────────────
PRICE ESTIMATION
────────────────────────────
Estimated Price: ₹ {int(price):,}  
Price per Sq Ft: ₹ {int(price/area):,}  
Confidence: {confidence*100:.2f}%  
Investment Grade: {grade}  

────────────────────────────
INSIGHT
────────────────────────────
Location has highest impact on house price.
Better kitchen and larger area increase value significantly.

────────────────────────────
RECOMMENDATION
────────────────────────────
{ "✔ Strong investment property" if grade=="HIGH VALUE"
 else "✔ Moderate investment option" if grade=="MEDIUM VALUE"
 else "⚠ High risk property"}
"""

    suggestion = (
        "Strong investment"
        if grade=="HIGH VALUE"
        else "Moderate investment"
        if grade=="MEDIUM VALUE"
        else "Risky property"
    )

    return report, fig, suggestion, confidence, grade


# ---------------- HISTORY ----------------
def history_fn():
    df = pd.DataFrame(history,
        columns=["Area","Bedrooms","Bathrooms","Kitchen","Location","Price"])

    df["Price"] = df["Price"].apply(lambda x: f"₹ {int(x):,}")
    return df


# ---------------- HOUSE IMAGES ----------------
houses = [
    ("https://images.unsplash.com/photo-1600585154340-be6161a56a0c", "Bangalore"),
    ("https://images.unsplash.com/photo-1600596542815-ffad4c1539a9", "Mumbai"),
    ("https://images.unsplash.com/photo-1605276374104-dee2a0ed3cd6", "Delhi NCR"),
    ("https://images.unsplash.com/photo-1501183638710-841dd1904471", "Hyderabad"),
]


# ---------------- CSS ----------------
css = """
.gradio-container {
    background: #f7f3ea !important;
    font-family: Georgia, serif !important;
    color: #1a1a1a !important;
}

button {
    background: #2e2e2e !important;
    color: white !important;
    border-radius: 6px !important;
    font-weight: bold;
}

button:hover {
    background: #000 !important;
}
"""


# ---------------- APP ----------------
with gr.Blocks(css=css) as app: # Reverted css parameter to gr.Blocks()

    with gr.Column(visible=True) as login_page:
        gr.Markdown("# 🏡 HOUSE PRICE PREDICTION SYSTEM")

        name = gr.Textbox(label="Name")
        password = gr.Textbox(label="Password", type="password")
        role = gr.Dropdown(["Student","Analyst","Investor"], label="Role")

        login_btn = gr.Button("LOGIN")
        msg = gr.Textbox()

    with gr.Column(visible=False) as report_page:

        gr.Markdown("# 📄 HOUSE PRICE REPORT")

        area = gr.Number(label="Area (sq ft)", value=1200)

        bedrooms = gr.Dropdown([1,2,3,4,5], value=3, label="Bedrooms")
        bathrooms = gr.Dropdown([1,2,3,4], value=2, label="Bathrooms")

        kitchen = gr.Slider(1,5,label="Kitchen Quality")
        location = gr.Slider(1,10,label="Location Score")

        btn = gr.Button("GENERATE REPORT")

        report = gr.Textbox(lines=30, label="DETAILED REPORT")
        chart = gr.Plot()

        suggestion = gr.Textbox(label="SUGGESTION")
        conf = gr.Number(label="CONFIDENCE")
        grade = gr.Textbox(label="GRADE")

        next1 = gr.Button("NEXT → IMAGES")

    with gr.Column(visible=False) as image_page:

        gr.Markdown("# 🏠 HOUSE IMAGES")

        html = "<div style='display:flex; flex-direction:column; gap:12px;'>"

        for img, loc in houses:
            html += f"""
            <div style="display:flex; gap:15px; align-items:center;
                        background:#fffdf7; padding:12px;
                        border:1px solid #ddd; border-radius:8px;">
                <img src="{img}" width="320" style="border-radius:8px;">
                <h3>📍 {loc}</h3>
            </div>
            """

        html += "</div>"

        gr.HTML(html)

        next2 = gr.Button("NEXT → INSIGHTS")

    with gr.Column(visible=False) as insight_page:

        gr.Markdown("# 📊 INSIGHTS")

        gr.Markdown("""
✔ Location is the most dominant factor in real estate pricing  
✔ Area determines base structural valuation  
✔ Bedrooms and bathrooms define livable comfort score  
✔ Kitchen quality reflects modern infrastructure level  
✔ Urban locations show faster appreciation rate  
✔ Properties near developed zones gain higher ROI  
✔ Mid-range houses depend heavily on balanced features  
✔ Luxury homes depend mostly on location + design synergy  
✔ AI models reduce human error in property valuation  
✔ Investment grading helps in risk-free decision making  

📈 This system is inspired by real estate analytics platforms
used in modern property prediction engines.
"""
)

        hist_btn = gr.Button("LOAD HISTORY")
        table = gr.Dataframe()


    # ---------------- FIX ----------------
    def do_login(n,p,r):
        if n and p:
            return gr.update(visible=False), gr.update(visible=True), f"Welcome {n}"
        return gr.update(), gr.update(), "Fail"

    def run_model(area, bedrooms, bathrooms, kitchen, location):
        return predict(area, bedrooms, bathrooms, kitchen, location)

    def history_fn():
        df = pd.DataFrame(history,
            columns=["Area","Bedrooms","Bathrooms","Kitchen","Location","Price"])

        df["Price"] = df["Price"].apply(lambda x: f"₹ {int(x):,}")
        return df


    login_btn.click(do_login,
        inputs=[name,password,role],
        outputs=[login_page,report_page,msg])

    btn.click(run_model,
        inputs=[area,bedrooms,bathrooms,kitchen,location],
        outputs=[report,chart,suggestion,conf,grade])

    next1.click(lambda: (gr.update(visible=False), gr.update(visible=True)),
        outputs=[report_page,image_page])

    next2.click(lambda: (gr.update(visible=False), gr.update(visible=True)),
        outputs=[image_page,insight_page])

    hist_btn.click(history_fn, outputs=table)

app.launch(share=True) # Removed css parameter from app.launch()