import pandas as pd
import json

# =========================
# EXTRACT
# =========================
df = pd.read_csv('SDW2023.csv')
users = df.to_dict(orient='records')

for user in users:
    user['news'] = []

# =========================
# TRANSFORM
# =========================
def generate_ai_news(user):
    return (
        f"{user['name']}, investir hoje é essencial para "
        f"construir um futuro financeiro mais seguro e estável."
    )

for user in users:
    news = generate_ai_news(user)
    user['news'].append({
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": news
    })

# =========================
# LOAD
# =========================
with open('users_with_news.json', 'w', encoding='utf-8') as f:
    json.dump(users, f, ensure_ascii=False, indent=2)

print("ETL finalizado com sucesso!")
