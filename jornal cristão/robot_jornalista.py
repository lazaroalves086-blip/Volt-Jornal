import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json
from dotenv import load_dotenv

load_dotenv()

SERPER_API_KEY = os.getenv('SERPER_API_KEY')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

def search_christian_news():
    url = "https://google.serper.dev/search"
    payload = json.dumps({
        "q": "notícias cristãs relevantes hoje",
        "hl": "pt-br",
        "gl": "br",
        "num": 10
    })
    headers = {
        'X-API-KEY': SERPER_API_KEY,
        'Content-Type': 'application/json'
    }
    
    response = requests.post(url, headers=headers, data=payload)
    return response.json()

def process_news_with_llm(news_data):
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }
    
    prompt = f"""
    Você é um editor-chefe de jornalismo cristão ético e profissional. Sua tarefa é formatar as seguintes notícias com tom jornalístico impecável.
    NUNCA assuma autoria dos textos ou imagens - SEMPRE inclua a fonte original e os créditos.
    
    Dados das notícias:
    {json.dumps(news_data, indent=2, ensure_ascii=False)}
    
    Retorne um JSON com a seguinte estrutura:
    {{
        "main_news": {{
            "title": "Título da notícia principal formatado",
            "summary": "Resumo jornalístico de 2-3 parágrafos",
            "image_url": "URL da imagem",
            "credits": "Fonte: [Nome do Site] | Créditos da imagem: [Créditos]"
        }},
        "secondary_news": [
            {{
                "title": "Título da notícia 1",
                "summary": "Resumo curto",
                "credits": "Fonte: [Nome do Site]"
            }},
            // mais notícias
        ],
        "devotional": "Texto devocional inspirador baseado em versículo bíblico"
    }}
    """
    
    payload = {
        "model": "gpt-3.5-turbo",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    }
    
    response = requests.post(url, headers=headers, json=payload)
    result = response.json()
    return json.loads(result['choices'][0]['message']['content'])

def update_html_with_news(news_content):
    with open('index.html', 'r', encoding='utf-8') as file:
        soup = BeautifulSoup(file, 'html.parser')
    
    soup.find(id='main-title').string = news_content['main_news']['title']
    soup.find(id='main-summary').string = news_content['main_news']['summary']
    soup.find(id='main-image')['src'] = news_content['main_news']['image_url']
    soup.find(id='main-credits').string = news_content['main_news']['credits']
    soup.find(id='devotional-text').string = news_content['devotional']
    
    for i, news in enumerate(news_content['secondary_news'][:3]):
        soup.find(id=f'news{i+1}-title').string = news['title']
        soup.find(id=f'news{i+1}-summary').string = news['summary']
        soup.find(id=f'news{i+1}-credits').string = news['credits']
    
    with open('index.html', 'w', encoding='utf-8') as file:
        file.write(str(soup))

def main():
    print("🔍 Buscando notícias cristãs...")
    raw_news = search_christian_news()
    
    print("📝 Processando notícias com IA...")
    processed_news = process_news_with_llm(raw_news)
    
    print("🔄 Atualizando arquivo HTML...")
    update_html_with_news(processed_news)
    
    print("✅ Jornal atualizado com sucesso!")

if __name__ == "__main__":
    main()
