# Automação de Disparos WhatsApp (Supabase + Z-API)

Um sistema em Python que lê contatos armazenados no Supabase, usa IA generativa (Google Gemini) para escrever uma mensagem personalizada para cada um e envia pelo WhatsApp usando a Z-API.

Projeto desenvolvido com foco em automação de comunicação, integração de APIs, uso responsável de IA generativa e consumo de banco de dados em nuvem.

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Supabase** (PostgreSQL em nuvem)
- **Google Gemini** (IA generativa, via SDK `google-genai`)
- **Z-API** (API de integração com WhatsApp)
- **Bibliotecas:** `supabase`, `google-genai`, `requests`, `python-dotenv`

## ⚙️ Setup do Banco de Dados (Supabase)

Crie uma tabela chamada `contatos` executando o seguinte script no SQL Editor do Supabase:

```sql
create table contatos (
  id uuid default gen_random_uuid() primary key,
  nome_contato text not null,
  telefone text not null,
  contexto text,
  mensagem_enviada boolean default false,
  mensagem_texto text
);
```

Se a tabela já existir da versão anterior, basta adicionar as colunas novas:

```sql
alter table contatos add column contexto text;
alter table contatos add column mensagem_texto text;
```

- `contexto` (opcional): informação usada pela IA para personalizar a mensagem.
- `mensagem_texto`: preenchida automaticamente com o texto que foi enviado.

## 🔐 Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto seguindo o modelo do arquivo `.env.example` (nunca suba o `.env` original para o GitHub). Ele deve conter a seguinte estrutura:

```env
SUPABASE_URL=sua_url_do_supabase
SUPABASE_KEY=sua_chave_anon_do_supabase

ZAPI_INSTANCE_ID=seu_id_da_instancia_zapi
ZAPI_TOKEN=seu_token_da_zapi

GEMINI_API_KEY=sua_chave_do_google_ai_studio
GEMINI_MODEL=gemini-3.6-flash
```

A chave do Gemini é gerada no [Google AI Studio](https://aistudio.google.com/). `GEMINI_MODEL` é opcional e permite trocar de modelo sem mexer no código.

## 🚀 Como Executar o Projeto

**1. Clone este repositório:**
```bash
git clone https://github.com/ArtsDevv/automacao-zapi-supabase.git
cd automacao-zapi-supabase
```

**2. Crie e ative um ambiente virtual:**
```bash
python -m venv venv
```

**3. Instale as dependências:**
```bash
pip install -r requirements.txt
```

**4. Revise as mensagens geradas pela IA (nada é enviado):**
```bash
python main.py --previa
```

**5. Execute o disparo:**
```bash
python main.py
```

## 📁 Estrutura

- `main.py`: orquestra o fluxo (busca, geração, envio e registro) e o modo `--previa`.
- `ia.py`: integração com o Gemini, regras do prompt e mensagem padrão de segurança.
- `whatsapp.py`: envio via Z-API.
- `database.py`: leitura e atualização dos contatos no Supabase.
- `config.py`: leitura das variáveis de ambiente.
