import os
import random

OPENAI_KEY = os.getenv("OPENAI_API_KEY")

# ---------------------------
# 🧠 fallback AI (بدون API)
# ---------------------------
def fake_ai(prompt):
    prefixes = ["تحلیل:", "بررسی:", "نتیجه:"]
    suffixes = ["نیاز به بررسی دارد.", "قابل توجه است.", "باید رسیدگی شود."]
    return f"{random.choice(prefixes)} {prompt} {random.choice(suffixes)}"

# ---------------------------
# 🤖 real AI (OpenAI)
# ---------------------------
def real_ai(prompt):
    try:
        from openai import OpenAI

        client = OpenAI(api_key=OPENAI_KEY)

        res = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You generate short report-style texts."},
                {"role": "user", "content": prompt}
            ]
        )

        return res.choices[0].message.content

    except:
        return fake_ai(prompt)