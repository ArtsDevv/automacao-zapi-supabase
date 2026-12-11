from google import genai
from google.genai import types
from config import GEMINI_API_KEY, GEMINI_MODEL

INSTRUCOES = """Você escreve mensagens curtas de WhatsApp em português do Brasil.
Regras:
- Tom cordial e natural, como uma pessoa escrevendo, sem parecer propaganda.
- No máximo 300 caracteres e no máximo 1 emoji.
- Chame o contato pelo primeiro nome e use o contexto informado.
- Não invente fatos, preços, datas ou promessas que não estejam no contexto.
- Responda apenas com o texto da mensagem, sem aspas e sem explicações."""

# Margem acima dos 300 pedidos no prompt; acima disso a resposta é descartada.
LIMITE_CARACTERES = 400

_cliente = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None


def mensagem_padrao(nome_contato):
    """Mensagem fixa usada quando a IA não está disponível ou falha."""
    return f"Olá, {nome_contato}! Tudo bem com você?"


def gerar_mensagem(nome_contato, contexto=None):
    """Gera uma mensagem personalizada com o Gemini.

    Só o primeiro nome e o contexto vão para a IA: o telefone e o nome
    completo nunca saem do sistema. Se algo der errado, volta para a
    mensagem padrão, para o disparo não parar.
    """
    if _cliente is None:
        print("⚠️ GEMINI_API_KEY ausente no .env: usando a mensagem padrão.")
        return mensagem_padrao(nome_contato)

    primeiro_nome = (nome_contato.split() or [nome_contato])[0]
    pedido = (
        f"Primeiro nome do contato: {primeiro_nome}\n"
        f"Contexto: {contexto or 'nenhum; é só uma mensagem de cortesia para retomar o contato'}"
    )

    try:
        resposta = _cliente.models.generate_content(
            model=GEMINI_MODEL,
            contents=pedido,
            config=types.GenerateContentConfig(
                system_instruction=INSTRUCOES,
                temperature=0.7,
            ),
        )
        texto = (resposta.text or "").strip().strip('"').strip()
    except Exception as e:
        print(f"⚠️ Erro ao gerar mensagem com IA para {nome_contato}: {e}")
        return mensagem_padrao(nome_contato)

    if not texto or len(texto) > LIMITE_CARACTERES:
        print(f"⚠️ Resposta da IA vazia ou longa demais para {nome_contato}: usando a mensagem padrão.")
        return mensagem_padrao(nome_contato)

    return texto
