from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
import time
import pyperclip
import sys

# =========================
# CONFIGURAÇÃO - EDGE
# =========================
edge_options = Options()
edge_options.add_experimental_option("detach", True)
edge_options.add_argument("--log-level=3") 

service = Service("caminho/para/seu/msedgedriver.exe")
driver = webdriver.Edge(service=service, options=edge_options)

driver.get("https://web.whatsapp.com")

print("\n Entrando no WhatsApp")
input(" Abra o grupo das vagas e, quando as mensagens aparecerem, aperte >ENTER< aqui...")

# =========================
# CARREGAMENTO E SCROLL
# =========================
print("\n Rolando para cima para puxar todas as mensagens...")
for _ in range(5):
    driver.execute_script("window.scrollBy(0, -800);")
    time.sleep(1)
print(" Extraindo  vagas...")

resultado = ""
vagas_contadas = 0

elementos = driver.find_elements(By.CSS_SELECTOR, "[data-pre-plain-text]")
if not elementos:
    elementos = driver.find_elements(By.XPATH, "//div[contains(@class, 'copyable-text')]//span")

for el in elementos:
    try:
        texto = el.text.strip()
        # Filtro
        if len(texto) > 30:
            vagas_contadas += 1
            resultado += f"\n=== VAGA {vagas_contadas} ===\n{texto}\n"
    except:
        continue

# =========================
# VALIDAÇÃO/PROMPT
# =========================
if not resultado:
    print("\n ERRO: Nenhuma vaga encontrada!(hora do choro e do desespero)")
    print("Dica: Certifique-se que as mensagens estão visíveis na tela antes de apertar ENTER.")
    sys.exit()

print(f"\n Sucesso! {vagas_contadas} mensagens capturadas.(alegria e felicidade)")

prompt = f"""
Vou te enviar várias vagas.

Regras:
- Cada vaga está separada por "=== VAGA X ==="
- NÃO misture vagas
- NÃO ignore nenhuma
- Gere um HTML completo para cada vaga

Use exatamente esse padrão:
<div class="vaga">
  <h3><strong>abc</strong></h3>
  <p><strong>Empresa:</strong> abc</p>
  <p><strong>Descrição da vaga:</strong> abc</p>
  <p><strong>Salário:</strong> R$ 0.000,00</p>
  <p><strong>Local:</strong> abc</p>
  <p><strong>Benefícios:</strong> abc</p>
  <p><strong>Contato:</strong> abc <br>
    WhatsApp: <a href="https://wa.me/5511991123456093312?text=Tenho%20interesse%20na%20vaga%20de%20assistente%20administrativo" target="_blank">(11) 99999-1111 (Enviar Currículo)</a>
  </p>
  <div class="como-se-destacar">
    <strong>Como se destacar:</strong> abc
  </div>
</div>

Agora processe todas as vagas abaixo:

{resultado}
"""

pyperclip.copy(prompt)

print("\n PROMPT COPIADO!")
print(" Abrindo o Gemini para você colar...(hora da magia)")
# =========================
# ABRINDO O MENINO GEMINI
# =========================
driver.execute_script("window.open('https://gemini.google.com/app', '_blank');")
print("\n FINALIZADO COM SUCESSO!")
print("1. O navegador vai continuar aberto.")
print("2. Vá na aba do Gemini.")
print("3. Pressione CTRL+V e envie.")
